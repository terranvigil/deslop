"""the detector: runs the rule table and the document-level checks over a Doc.

findings carry char offsets into the original file, the line, the matched
text, the rule id, layer, severity and fix hint. text output reproduces the
bash script's "line N: <tell> -> <fix>" lines in file order.
"""

import json
import math
import re
import sys
from dataclasses import dataclass, asdict

import os

from . import rules as R
from . import contrast as C
from . import metrics as M
from . import project as P
from . import text as T
from .text import Doc, Block, sentences, sentence_lengths


@dataclass
class Finding:
    rule: str
    layer: str
    severity: int
    label: str
    fix: str
    line: int
    start: int
    end: int
    text: str
    scope: str = "sentence"
    tier: str = "standard"
    counted: bool = True  # weak findings outside a cluster and advisories don't count

    def as_text(self) -> str:
        tail = "" if self.counted else f" ({'advisory' if self.tier == 'advisory' else 'weak alone'})"
        return f"line {self.line}: {self.label} -> {self.fix}{tail}"


class Detector:
    def __init__(self, src: str, config: dict | None = None, pr: bool = False):
        # an HTML page is checked as the Markdown a reader sees; line numbers
        # then refer to that text
        self.html = T.is_html(src)
        self.doc = Doc(T.html_to_markdown(src) if self.html else src)
        self.config = config or {}
        self.pr = pr  # also run the PR-description checks in pr.py
        self.findings: list[Finding] = []
        self._compiled = [(rid, layer, sev, label, fix, re.compile(pat, flags), scope)
                          for rid, layer, sev, label, fix, pat, flags, scope in R.PATTERNS]
        words = {w: R.word_fix(w) for w in R.WORDS}
        phrases = dict(R.PHRASES)
        # config layers, merged in order: curated (rules.py), fingerprint
        # (measured), personal (pet peeves). later layers win.
        for name in ("fingerprint.json", "personal.json"):
            path = os.path.join(os.path.dirname(__file__), "data", name)
            if os.path.exists(path):
                with open(path, encoding="utf-8") as fh:
                    extra = json.load(fh)
                words.update({k.lower(): v for k, v in extra.get("words", {}).items()})
                phrases.update({k.lower(): v for k, v in extra.get("phrases", {}).items()})
        def word_pattern(w: str) -> re.Pattern:
            exclude = R.WORD_EXCLUDE_AFTER.get(w.lower())
            tail = r"(?!\s+" + exclude + r")" if exclude else ""
            return re.compile(r"\b" + re.escape(w) + r"\b" + tail, re.I)

        self._words = [(w, fix, word_pattern(w)) for w, fix in words.items()]
        def phrase_pattern(p: str) -> re.Pattern:
            # word boundaries where the phrase starts or ends on a letter, so
            # "sit on" doesn't match "sit one"
            return re.compile(("\\b" if p[:1].isalnum() else "") + re.escape(p) + ("\\b" if p[-1:].isalnum() else ""), re.I)

        self._phrases = [(p, fix, phrase_pattern(p)) for p, fix in phrases.items()]
        # plain-language suggestions (GSA's simple-words table): advisory only
        plain = {}
        path = os.path.join(os.path.dirname(__file__), "data", "plain-words.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                plain = json.load(fh).get("words", {})
        self._plain = [(p, fix, phrase_pattern(p)) for p, fix in plain.items() if p not in words and p not in phrases]

    # ----------------------------------------------------------------- helpers
    def add(self, rule, layer, sev, label, fix, start, end, text=""):
        self.findings.append(Finding(rule, layer, sev, label, fix, self.doc.line_of(start), start, end, text, R.fix_scope(rule), R.tier(rule)))

    def scan(self, blocks: list[Block], pat: re.Pattern, rule, layer, sev, label, fix, exclude: re.Pattern | None = None):
        keep = R.CONTEXT_FILTERS.get(rule.removeprefix("word:").lower() if rule.startswith("word:") else rule)
        for b in blocks:
            for m in pat.finditer(b.text):
                if exclude and exclude.match(b.text, m.start()):
                    continue
                if keep and not keep(b.text, m.start(), m.end()):
                    continue
                self.add(rule, layer, sev, label, fix, b.start + m.start(), b.start + m.end(), m.group(0))

    # -------------------------------------------------------------- pattern rules
    def run_patterns(self):
        d = self.doc
        headings = [b for b in d.blocks if b.kind == "heading"]
        for w, fix, pat in self._words:
            self.scan(d.blocks, pat, "word:" + w, "lexical", 2 if w.lower() in R.VERB_WORDS else 1, f"banned word '{w}'", fix)
        for p, fix, pat in self._phrases:
            self.scan(d.blocks, pat, "phrase:" + p, "lexical", 1, f"banned phrase '{p}'", fix)
        for p, fix, pat in self._plain:
            self.scan(d.prose_blocks, pat, "plain-word:" + p, "lexical", 1, f"plainer word for '{p}'", fix)
        for rid, layer, sev, label, fix, pat, scope in self._compiled:
            blocks = headings if scope == "heading" else (d.prose_blocks if scope == "prose" else d.blocks)
            self.scan(blocks, pat, rid, layer, sev, label, fix)
        need, per = R.JOIN_DENSITY
        for rid, layer, sev, label, fix, pat, flags, _ in R.DENSITY_PATTERNS:
            rx = re.compile(pat, flags)
            for b in d.blocks:
                ms = list(rx.finditer(b.text))
                if len(ms) >= need and len(ms) * per > len(sentences(b.text)):
                    for m in ms:
                        self.add(rid, layer, sev, label, fix, b.start + m.start(), b.start + m.end(), m.group(0))
        ours = [(f.start, f.end) for f in self.findings if f.rule in C.OUR_CONTRAST_RULES]
        for name, pat in C.COMPILED:
            for b in d.blocks:
                for m in pat.finditer(b.text):
                    s0, e0 = b.start + m.start(), b.start + m.end()
                    if any(s0 < e and s < e0 for s, e in ours):
                        continue
                    ours.append((s0, e0))
                    self.add("contrast:" + name, "structural", 2, f"contrast frame ({name})", "state the positive claim; drop the negated half", s0, e0, m.group(0)[:80])
        for b in d.blocks:
            for name, a, z in C.stage2(b.text):
                s0, e0 = b.start + a, b.start + z
                if any(s0 < e and s < e0 for s, e in ours):
                    continue
                ours.append((s0, e0))
                self.add("contrast:" + name, "structural", 2, f"contrast frame ({name})", "state the positive claim; drop the negated half", s0, e0, b.text[a:z][:80])
        self.scan(d.blocks, R.QUANT_TAIL, "quantifier-tail", "structural", 2, "quantifier appositive tail",
                  "give it a verb or its own clause, not a tacked-on ', both/each/all X'", exclude=R.QUANT_TAIL_EXCLUDE)
        # file paths shown as code in running prose, outside fenced blocks
        off, fenced = 0, False
        for line in d.src.split("\n"):
            if T.FENCE.match(line.strip()):
                fenced = not fenced
            elif not fenced:
                for m in R.CODE_PATH.finditer(line):
                    self.add("code-path-text", "structural", 1, "file path shown as code",
                             "name the file by what it holds and link it: [stall map](url)",
                             off + m.start(), off + m.end(), m.group(0))
            off += len(line) + 1
        # italic subtitle: first non-blank line after an H1 that is wrapped in * or _
        cleaned_lines = d.cleaned.split("\n")
        prev = ""
        for i, line in enumerate(cleaned_lines):
            if re.match(r"^[*_][^*_].*[*_]\s*$", line) and re.match(r"^# ", prev):
                off = sum(len(l) + 1 for l in cleaned_lines[:i])
                self.add("italic-subtitle", "structural", 2, "italic subtitle under title", "fold it into the opening paragraph", off, off + len(line), line)
            elif re.match(r"^# ", prev) and re.match(r"^[^#*_>|`\-\d\s<!\[][^\n]*[^.!?:\s]\s*$", line) and len(line.split()) >= 6 \
                    and i + 1 < len(cleaned_lines) and not cleaned_lines[i + 1].strip():
                off = sum(len(l) + 1 for l in cleaned_lines[:i])
                self.add("tagline-subtitle", "structural", 2, "tagline under the title", "drop it, or state one plain fact as a sentence", off, off + len(line), line)
            if line.strip():
                prev = line

        # appositive caption: a bold-only line or image alt text with the
        # same noun-comma-noun shape as an appositive heading, e.g. a
        # figure captioned "**One queue, four policies**".
        APPOS_SHAPE = r"[^,.:!?]{2,44}, [^,.:!?]{2,44}"
        BOLD_LINE = re.compile(r"^(\*\*" + APPOS_SHAPE + r"\*\*)$")
        ALT_TEXT = re.compile(r"(!\[" + APPOS_SHAPE + r"\])")
        for i, line in enumerate(cleaned_lines):
            m = BOLD_LINE.match(line.strip()) or ALT_TEXT.search(line)
            if m:
                off = sum(len(l) + 1 for l in cleaned_lines[:i]) + line.find(m.group(1))
                self.add("appositive-heading", "structural", 2, "appositive caption or alt text", "name the subject plainly; if the second half matters, give it a verb", off, off + len(m.group(1)), m.group(1))

    # ------------------------------------------------------- document-level rules
    def run_document(self):
        d = self.doc
        cleaned, prose = d.cleaned, d.prose
        words_all = d.words()
        words_prose = len(prose.split())

        def first(pat: re.Pattern, text=cleaned):
            m = pat.search(text)
            return (m.start(), m.end(), m.group(0)) if m else (0, 0, "")

        def over_blocks(pat: re.Pattern):
            """count over unwrapped prose blocks; return (n, first_start, first_end, text)."""
            n, hit = 0, None
            for b in d.prose_blocks:
                for m in pat.finditer(b.text):
                    n += 1
                    if hit is None:
                        hit = (b.start + m.start(), b.start + m.end(), m.group(0))
            return (n,) + (hit or (0, 0, ""))

        def count_word(w, text=cleaned):
            return len(re.findall(r"\b" + re.escape(w) + r"\b", text, re.I))

        for w in R.OVERUSED_QUALIFIERS:
            n = count_word(w)
            if n >= 3:
                s, e, t = first(re.compile(r"\b" + w + r"\b", re.I))
                self.add("overused:" + w, "lexical", 3, f"overused qualifier '{w}' ({n} times)", "keep one; vary or cut the rest", s, e, t)
        for w in R.LLM_ADVERBS:
            n = count_word(w)
            if n >= 2:
                s, e, t = first(re.compile(r"\b" + w + r"\b", re.I))
                self.add("llm-adverb:" + w, "lexical", 3, f"LLM-marker adverb '{w}' ({n} times)", "cut it; the sentence carries its own emphasis", s, e, t)
        for w in R.OVERUSED_WORDS:
            n = count_word(w)
            if n >= 2:
                s, e, t = first(re.compile(r"\b" + w + r"\b", re.I))
                self.add("overused:" + w, "lexical", 3, f"overused word '{w}' ({n} times)", "keep it where it's the established term; name the concrete thing elsewhere", s, e, t)

        for w, (need, per_1k) in R.FINGERPRINT.items():
            n = count_word(w, prose)
            if n >= need and n * 1000 > per_1k * max(1, words_prose):
                s, e, t = first(re.compile(r"\b" + w + r"\b", re.I))
                self.add("overused:" + w, "lexical", 3, f"overused '{w}' ({n} times)", "keep the ones a reader needs; say the source or the place directly", s, e, t)

        # colon-splice cadence: 5+ and denser than 1 per 240 words. the script
        # said 1 per 20 non-blank lines, which depends on wrap width; 240 words
        # is that threshold at a typical 12-word line.
        n, s, e, t = over_blocks(re.compile(r"[a-z]: [a-z]"))
        if n >= 5 and n * 240 > words_prose:
            self.add("colon-splice", "structural", 3, f"colon-splice cadence ({n} instances)", "restructure most into plain sentences; keep the few that earn it", s, e, t)
        n, s, e, t = over_blocks(re.compile(r"[a-z]; [a-z]"))
        if n >= 2:
            self.add("semicolon-chain", "structural", 3, f"semicolon-chain cadence ({n} instances)", "split them into sentences; at most one semicolon per document", s, e, t)

        # monotone rhythm: 4 consecutive sentences of 8+ words with spread <= 3, per paragraph
        for b in d.prose_blocks:
            if b.kind != "paragraph":
                continue
            lens = sentence_lengths(b.text)
            for i in range(len(lens) - 3):
                win = lens[i:i + 4]
                if min(win) >= 8 and max(win) - min(win) <= 3:
                    self.add("monotone-rhythm", "structural", 3, "monotone sentence rhythm (4 similar-length sentences)", "vary the lengths: fold two together, or cut one short", b.start, b.end, "")
                    break

        # staccato: 4+ consecutive sentences of 7 words or fewer in one
        # paragraph, fragments included. the overcorrected tell (tells 28a).
        # reference lists split into fake short sentences, so they're skipped.
        for b in d.prose_blocks:
            if b.kind != "paragraph" or R.CITATION.search(b.text):
                continue
            ss = sentences(b.text)
            run = []
            for s in ss + [""]:
                if s and len(s.split()) <= R.STACCATO_WORDS:
                    run.append(s)
                    continue
                if len(run) >= R.STACCATO_RUN:
                    i = max(0, b.text.find(run[0]))
                    j = b.text.find(run[-1], i)
                    j = len(b.text) if j < 0 else j + len(run[-1])
                    self.add("staccato-run", "structural", 2, f"staccato run ({len(run)} short sentences in a row)",
                             "join the sentences that belong together; let one run long with its reason or example",
                             b.start + i, b.start + j, " ".join(x.strip() for x in run))
                run = []

        # slogans: a verbless fragment triple, and a short closing kicker
        for b in d.prose_blocks:
            if b.kind not in ("paragraph", "item") or R.CITATION.search(b.text):
                continue
            ss = sentences(b.text)
            run = []
            for s in ss + [""]:
                if s and len(s.split()) <= R.FRAGMENT_WORDS and not R.FRAGMENT_VERBISH.search(s):
                    run.append(s)
                    continue
                if len(run) >= 3:
                    i = max(0, b.text.find(run[0]))
                    j = b.text.find(run[-1], i)
                    j = len(b.text) if j < 0 else j + len(run[-1])
                    self.add("slogan-triple", "structural", 2, f"slogan: {len(run)} verbless fragments in a row",
                             "say it as a sentence with a subject and a verb", b.start + i, b.start + j, " ".join(x.strip() for x in run))
                run = []
            if len(ss) >= 2:
                last = ss[-1].strip().rstrip(".!")
                if len(last.split()) <= R.KICKER_WORDS and R.KICKER.search(last):
                    i = max(0, b.text.rfind(last))
                    self.add("closing-kicker", "structural", 2, "closing kicker", "end on the last fact; cut the line that sums it up",
                             b.start + i, b.start + i + len(last), last)

        # fresh bare subjects: 4+ consecutive sentences each opening "The
        # X"/"A X"/"An X", none threaded back by a pronoun or connective
        for b in d.prose_blocks:
            if b.kind != "paragraph":
                continue
            run = 0
            for s in sentences(b.text):
                s = s.strip()
                first = s.split()[0].lower().strip(".,;:") if s.split() else ""
                if first in R.FRESH_SUBJECT_BREAK:
                    run = 0
                    continue
                run = run + 1 if R.FRESH_SUBJECT.match(s) else 0
                if run >= 4:
                    self.add("fresh-subjects", "grammatical", 2, "run of fresh bare subjects (4+ sentences, none threaded to the last)", "thread it (subordinate, connect, lead with the point) or make it a real list", b.start, b.end, "")
                    break

        # authorless voice and hedge floor, 300+ words
        if words_all > 300:
            fp = sum(count_word(w) for w in R.FIRST_PERSON)
            if fp == 0:
                self.add("authorless", "discourse", 3, f"authorless voice (no I/we/our in {words_all} words)", "the author exists: decisions read 'we chose X because', not 'X was chosen'", 0, 0, "")
            h = sum(count_word(w) for w in R.HEDGES)
            if h == 0:
                self.add("no-hedges", "discourse", 3, "no hedges in the whole document", "say what you are unsure of: probably, usually, I suspect, roughly", 0, 0, "")

        # numbers: per sentence and per paragraph, on prose paragraphs only
        for b in d.prose_blocks:
            if b.kind != "paragraph":
                continue
            worst = 0
            for s in sentences(b.text):
                s2 = R.ISO_DATE.sub("", s); s2 = R.VERSION.sub("", s2); s2 = R.IDENT_LETTER_FIRST.sub("", s2); s2 = R.IDENT_DIGIT_FIRST.sub("", s2)
                n = len(R.FIGURE.findall(s2)) + len(R.NUMERAL_WORDS.findall(s2))
                worst = max(worst, n)
            if worst > 3:
                self.add("number-dense-sentence", "discourse", 2, f"number-dense sentence ({worst} figures)", "keep the one figure the claim needs; move the rest to a table, or to other sentences in a memo, letter or postmortem", b.start, b.end, "")
            t = R.IDENT_LETTER_FIRST.sub("", b.text); t = R.IDENT_DIGIT_FIRST.sub("", t)
            digits = len(re.findall(r"[0-9]", t))
            if digits > 12:
                self.add("number-dense-paragraph", "discourse", 2, f"number-dense paragraph ({digits} digits)", "state the takeaway in prose; put the values in a table, or spread them across paragraphs in a memo, letter or postmortem", b.start, b.end, "")
            raw = R.LINK_TARGET_RAW.sub("]", d.src[b.start:b.end])
            n = kinds = 0
            for rx in R.SPECIFICS:
                k = len(rx.findall(raw))
                n, kinds = n + k, kinds + (k > 0)
                raw = rx.sub(" ", raw)
            w = len(d.src[b.start:b.end].split())
            if kinds >= 3 and n >= R.FACT_DENSE_MIN and n * 100 >= R.FACT_DENSE_PER_100W * w:
                self.add("fact-dense-paragraph", "discourse", 2, f"facts interlaced through the story ({n} specifics in {w} words)", "tell the story in plain prose; move ids, versions, counts and links to a list at the end", b.start, b.end, "")

        # hedge stack: 3+ hedges in one sentence
        for b in d.prose_blocks:
            if b.kind == "heading":
                continue
            for s in sentences(b.text):
                n = len(R.HEDGE_STACK.findall(s))
                if n >= 3:
                    i = b.text.find(s)
                    i = 0 if i < 0 else i
                    self.add("hedge-stack", "discourse", 2, f"hedge stack ({n} hedges in one sentence)", "keep the one hedge the uncertainty needs, or commit", b.start + i, b.start + i + len(s), s[:60])

        # table values restated in prose
        table_text = "\n".join(l for l in cleaned.split("\n") if l.strip().startswith("|") or l.count("|") >= 2)
        if table_text.strip():
            noid = R.IDENT_LETTER_FIRST.sub("", prose); noid = R.IDENT_DIGIT_FIRST.sub("", noid)
            for num in sorted(set(re.findall(r"[0-9]+[,.][0-9]+|[0-9]{3,}", table_text))):
                i = noid.find(num)
                if i >= 0:
                    self.add("table-restated", "discourse", 2, f"table value restated in prose ('{num}')", "name the takeaway in prose; let the table hold the value", i, i + len(num), num)

        # every heading cut from one template: the same opening word on most
        # H2/H3 headings
        heads = [b for b in d.blocks if b.kind == "heading" and re.match(r"#{2,3} ", b.text)]
        firsts = [re.sub(r"^#+\s*", "", b.text).split()[0].lower() for b in heads if b.text.split()[1:]]
        if len(firsts) >= R.HEADING_TEMPLATE_MIN:
            top = max(set(firsts), key=firsts.count)
            if firsts.count(top) >= R.HEADING_TEMPLATE_SHARE * len(firsts):
                self.add("heading-template", "structural", 3, f"headings cut from one template ({firsts.count(top)} of {len(firsts)} open with '{top}')",
                         "name each section by what it says; let the shapes differ", heads[0].start, heads[0].end, "")

        # thematic breaks
        hrs = [b for b in d.blocks if b.kind == "hr"]
        if len(hrs) >= 3:
            self.add("thematic-breaks", "structural", 3, f"thematic breaks as section glue ({len(hrs)} rules)", "headings separate sections; delete the rules", hrs[0].start, hrs[0].end, "---")

        # flat rhythm across the document: 15+ sentences, sd < 5 or cv < 0.45
        lens = [len(s.split()) for s in re.split(r"[.!?]", prose) if len(s.split()) > 3]
        if len(lens) >= 15:
            m = sum(lens) / len(lens); sd = math.sqrt(sum(x * x for x in lens) / len(lens) - m * m)
            self.metrics.update(sentence_mean=round(m, 1), sentence_sd=round(sd, 1), sentence_cv=round(sd / m, 2) if m else 0)
            if sd / m < 0.45 or sd < 5:
                self.add("flat-rhythm", "structural", 3, f"flat sentence rhythm across the document (sd {sd:.1f} words, cv {sd / m:.2f}; human prose runs sd near 8)", "vary the lengths: fold sentences together, let one run long, cut one short", 0, 0, "")

        # rule of three: 3+ triples
        n, s, e, t = over_blocks(R.TRIPLE)
        if n >= 3:
            self.add("rule-of-three", "structural", 3, f"rule of three ({n} triples)", "keep one; make the others two items or four", s, e, t)

        # contrast as a habit: 4+ and denser than 1 per 400 words
        n, s, e, t = over_blocks(R.CONTRAST)
        if n >= 4 and n * 400 > words_prose:
            self.add("contrast-habit", "structural", 3, f"contrast as a habit ({n} in {words_prose} words)", "state the fact; keep a foil only where the other option was real", s, e, t)

        # dash and semicolon budget: 1 per 1000 words, minimum 1
        allowed = max(1, words_prose // 1000)
        breaks = len(re.findall("—|–|[a-zA-Z,)] +- +[a-zA-Z(]|;", prose))
        self.metrics.update(interrupters=breaks, interrupters_allowed=allowed)
        if breaks > allowed:
            self.add("dash-budget", "structural", 3, f"dash/semicolon budget ({breaks} in {words_prose} words, allowed {allowed})", "most are a comma or a full stop; keep the one that earns it", 0, 0, "")

        # one name per thing: the same camelCase/PascalCase identifier
        # spelled two ways in the document (UserId vs UserID). code spans
        # are already blanked, so this only sees prose/heading references,
        # not real code.
        first_spelling: dict[str, str] = {}
        flagged: set[str] = set()
        for m in R.NAME_VARIANT.finditer(cleaned):
            term = m.group(0)
            key = term.lower()
            if key not in first_spelling:
                first_spelling[key] = term
            elif first_spelling[key] != term and key not in flagged:
                flagged.add(key)
                self.add("name-drift", "lexical", 2, f"one thing, two spellings ('{first_spelling[key]}' and '{term}')",
                         "pick one spelling and use it everywhere", m.start(), m.end(), term)

    # ------------------------------------------------------------- metric rules
    def run_metrics(self):
        d = self.doc
        m = M.compute(d.prose_blocks, d.prose)
        spans = m.pop("_participial_spans")
        bullet_lists = m.pop("_bullet_lists")
        self.metrics.update(m)
        for g in bullet_lists:
            if g["same_bold_label"]:
                self.add("symmetric-bullets", "structural", 2,
                         f"symmetric bullet list ({g['n']} items, all opening with a bold label)",
                         "let the items differ in length and shape; fold the label into the sentence or drop it",
                         g["start"], g["end"], "")
        sec_t = R.THRESHOLDS["section_weight_cv"]
        sec_cv = m["section_weight_cv"]
        if sec_t and sec_cv is not None and sec_cv < sec_t:
            self.add("even-section-weight", "structural", 3,
                     f"even section weight ({m['section_count']} sections, word-count cv {sec_cv:.2f}; human docs run above {sec_t:.1f})",
                     "let the hard part take more room; sections don't need to match", 0, 0, "")
        share = m["clipped_opener_share"]
        if share is not None and share > R.THRESHOLDS["clipped_opener_share"]:
            self.add("clipped-openers", "structural", 3,
                     f"clipped paragraph openers ({share:.0%} of paragraphs open with a short declaration)",
                     "open with a full sentence that says the actual thing; keep the short opener where it lands", 0, 0, "")
        t = R.THRESHOLDS["participial_post_comma_per_1k"]
        rate = m["participial_post_comma_per_1k"]
        if t and rate > t and d.words() >= 300:
            self.add("participial-rate", "grammatical", 3,
                     f"participial clause rate ({rate:.1f} per 1k words after a comma; human prose runs under {t:.0f})",
                     "end sentences at the fact; say the consequence in its own sentence", 0, 0, "")
            # the instances the named trailing-participial rule didn't already flag
            named = [(f.start, f.end) for f in self.findings if f.rule == "trailing-participial"]
            for s0, e0, w in spans:
                if d.cleaned[max(0, s0 - 2):s0] == ", " and not any(s < e0 and s0 < e for s, e in named):
                    self.add("participial-instance", "grammatical", 1, f"participial clause after a comma ('{w}')",
                             "end the sentence at the fact", s0, e0, w)

    def drop_quoted(self):
        """a document about writing quotes the tells it discusses: drop
        findings that sit wholly inside a double-quoted span."""
        spans = []
        for b in self.doc.blocks:
            for m in R.QUOTED.finditer(b.text):
                spans.append((b.start + m.start(), b.start + m.end()))
        if spans:
            self.findings = [f for f in self.findings if f.rule in R.QUOTE_KEEP or f.end <= f.start
                             or not any(s < f.start and f.end <= e for s, e in spans)]

    def run_soft(self):
        """metric checks that only count alongside other findings."""
        m, t = self.metrics, R.THRESHOLDS
        if len(self.counted) < t["soft_min_findings"] or self.doc.words() < 300:
            return
        if m["nominalizations_per_1k"] > t["nominalizations_soft_per_1k"]:
            self.add("nominalization-rate", "grammatical", 2,
                     f"nominalizations ({m['nominalizations_per_1k']:.0f} per 1k words, above the human p95)",
                     "give the actions back to verbs: 'we decided', not 'the decision was made'", 0, 0, "")
        pcv, sd = m["paragraph_cv"], m["sentence_sd"]
        if pcv is not None and sd is not None and pcv < t["uniform_paragraph_cv"] and sd < t["uniform_sentence_sd"]:
            self.add("uniform-shape", "structural", 2, f"uniform shape (paragraph-length cv {pcv:.2f}, sentence-length sd {sd:.1f})",
                     "let paragraphs and sentences differ in length with what they carry", 0, 0, "")
        base = (R.BASELINE.get("pos_templates_per_token") or {}).get("p95")
        if base and m["pos_templates_per_token"] and m["pos_templates_per_token"] > base:
            self.add("pos-templates", "structural", 2, f"repeated syntactic templates ({m['pos_templates_per_token']:.3f} per token, author p95 {base})",
                     "vary how sentences are built, not only which words fill them", 0, 0, "")

    def clusters(self) -> list[dict]:
        """paragraphs with several findings: the signal. weak findings in a
        cluster count; outside one they don't."""
        out = []
        need = R.THRESHOLDS["cluster_min_findings"]
        for f in self.findings:
            f.counted = f.tier not in ("weak", "advisory")
        for b in self.doc.blocks:
            if b.kind not in ("paragraph", "item"):
                continue
            hits = [f for f in self.findings if b.start <= f.start < b.end and f.tier != "advisory" and f.rule not in ("flat-rhythm", "dash-budget", "participial-rate", "pr-length", "pr-number-dense")]
            # weak findings alone (four curly quotes) aren't a cluster
            if len(hits) >= need and any(f.tier != "weak" for f in hits):
                out.append({"line": b.line, "findings": len(hits), "rules": sorted({f.rule.split(":")[0] for f in hits})})
                for f in hits:
                    f.counted = True
        return out

    @property
    def counted(self) -> list[Finding]:
        return [f for f in self.findings if f.counted]

    # ------------------------------------------------------------------- driver
    def run(self):
        self.metrics = {"words": self.doc.words(), "words_prose": len(self.doc.prose.split())}
        self.run_patterns()
        self.run_document()
        self.run_metrics()
        if self.pr:
            from . import pr as PR
            PR.run(self)
        if self.config:
            self.findings = [f for f in self.findings if not P.suppressed(f.rule, self.config)]
        self.findings.sort(key=lambda f: (f.line, f.start, f.rule))
        self.drop_quoted()
        self.clusters()
        self.run_soft()
        if self.config:
            self.findings = [f for f in self.findings if not P.suppressed(f.rule, self.config)]
        self.findings.sort(key=lambda f: (f.line, f.start, f.rule))
        clusters = self.clusters()
        counted = self.counted
        w = max(1, self.metrics["words"])
        by_layer = {}
        for f in counted:
            by_layer[f.layer] = by_layer.get(f.layer, 0) + 1
        self.metrics.update(
            findings=len(counted),
            uncounted=len(self.findings) - len(counted),
            p0=sum(f.tier == "p0" for f in counted),
            findings_per_1k=round(len(counted) * 1000 / w, 2),
            by_layer=by_layer,
            score=round(sum(f.severity for f in counted) * 1000 / w, 2),
            clusters=clusters,
        )
        return self

    def as_json(self) -> str:
        return json.dumps({"metrics": dict(self.metrics, source="html" if self.html else "text"),
                           "findings": [asdict(f) for f in self.findings]}, indent=2)

    def as_text(self) -> str:
        # plain-word suggestions are many and mild: --json lists them, text
        # gives a count
        plain = sum(f.rule.startswith("plain-word:") for f in self.findings)
        tail = f"advisory: {plain} plainer-word suggestion(s) (--json lists them)\n" if plain else ""
        shown = [f for f in self.findings if f.counted or (f.tier == "advisory" and not f.rule.startswith("plain-word:"))]
        if not self.counted:
            return "clean: no mechanical tells found\n" + "".join(f.as_text() + "\n" for f in shown) + tail
        out = "".join(f.as_text() + "\n" for f in shown)
        cl = self.metrics.get("clusters") or []
        if cl:
            out += "clusters: " + ", ".join(f"line {c['line']} ({c['findings']} findings)" for c in cl) + "\n"
        return out + tail


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    # check_tells.sh cds into scripts/ and passes the caller's cwd here
    cwd = os.environ.get("DESLOP_CWD") or os.getcwd()
    if "--changed" in argv:
        strict = "--strict" in argv
        rest = [a for a in argv if a not in ("--changed", "--json", "--strict")]
        if len(rest) > 1 or any(a.startswith("--") for a in rest):
            print("usage: check_tells.sh [--json] [--strict] --changed [base]", file=sys.stderr)
            return 255
        return P.run_changed(cwd, rest[0] if rest else None, "--json" in argv, strict)
    argv = [a if a.startswith("--") else os.path.join(cwd, a) for a in argv]
    if "--diff" in argv:
        from .diff import main as diff_main
        return diff_main(argv)
    as_json = "--json" in argv
    as_pr = "--pr" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print("usage: python3 -m deslop [--json] [--pr] <file>", file=sys.stderr)
        return 255
    try:
        src = open(args[0], encoding="utf-8", errors="replace").read()
    except OSError:
        print("usage: python3 -m deslop [--json] [--pr] <file>", file=sys.stderr)
        return 255
    det = Detector(src, P.load_config(P.find_config(args[0])), pr=as_pr).run()
    sys.stdout.write(det.as_json() + "\n" if as_json else det.as_text())
    return min(255, len(det.counted))

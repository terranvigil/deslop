"""not-x-but-y patterns, ported from slop-score's regexes-stage1.js and
regexes-stage2.js.

MIT, copyright 2025 Sam Paech. stage 1 carries guards ours lack: a reporter
frame ("she knew that it wasn't ...") and a following subordinator ("but
when ...") are not contrasts. stage 2 runs on a stream where each verb is
replaced by VERB. that needs spaCy and an English model; without them only
the stage 2 patterns that never mention VERB run, on the plain text.

matches that overlap one of our own scaffold findings are dropped in
detect.py so a contrast is counted once.
"""

import re

MAXG = 160
PRON = r"(?:it|they|this|that)"
BE = r"(?:is|are|was|were)"
BE_NEG = r"(?:is\s+not|are\s+not|was\s+not|were\s+not|isn't|aren't|wasn't|weren't|ain't)"
SS = r"(?:^|(?<=[.?!]\s))"
Q = "[\"“”']"

STAGE1 = [
    # 1) "not X, but Y"
    ("not-but", r"\b(?:(?:" + BE_NEG + r")|not(?!\s+(?:that|only)\b))\s+"
     r"(?:(?!\bbut\b|[.?!]).){1,100}?"
     r"[,;:]\s*but\s+"
     r"(?!when\b|while\b|which\b|who\b|whom\b|whose\b|where\b|if\b|that\b|as\b|because\b|although\b|though\b|till\b|until\b|unless\b|"
     r"here\b|there\b|then\b|my\b|we\b|I\b|you\b|it\s+seems\b|it\s+appears\b|it\s+felt\b|it\s+looks?\b|anything\b)"),
    # 2) dash form "not/n't ... - pron BE/verb"
    ("not-dash", r"\b(?:\w+n't|not)\s+(?:just|only|merely)?\s+"
     r"(?:(?![.?!]).){1," + str(MAXG) + r"}?"
     r"(?:-|\s-\s|[—–])\s*"
     + PRON + r"\s+(?:(?:'re|are|'s|is|were|was)\b|(?!'re|are|'s|is|were|was)[*_~]*[a-z]\w*)"),
    # 3) "It/They BE not ... . It/They BE ..."
    ("pron-be-not-sep-be", SS + r"\s*" + Q + r"?"
     r"(?:(?:" + PRON + r"\s+" + BE + r"\s+not)|(?:" + PRON + r"\s+" + BE + r"n't)|(?:it's|they're|that's)\s+not)\b"
     r"[^.?!]{0," + str(MAXG) + r"}[.;:?!]\s*" + Q + r"?"
     + PRON + r"\s+(?:" + BE + r"|(?:'s|'re))\b(?!\s+not\b)"),
    # 4) NP-led "... wasn't ... . It/They BE ..." with reporter-frame guards
    ("np-be-not-sep-they-be", SS + r"\s*"
     r"(?![^.?!]{0,80}\b(?:knew|know|thought|think|said|says|told|heard|learned)\b[^.?!]{0,40}?\bthat\b)"
     r"(?!\s*not\s+without\b)"
     r"(?![^.?!]{0,50}\bnot\s+put\b)"
     r"[^.?!]{0," + str(MAXG) + r"}?\b(?:" + BE_NEG + r")\b[^.?!]{0," + str(MAXG) + r"}[.;:?!]\s*"
     + Q + r"?" + PRON + r"\b(?:'re|\s+(?:are|were|is|was))\b(?!\s+not\b)"),
    # 5) "no longer ... ; it/they was ..."
    ("no-longer-sep", SS + r"\s*[^.?!]{0," + str(MAXG) + r"}\bno\s+longer\b[^.;:?!]{0," + str(MAXG) + r"}"
     r"[.;:?!]\s*(?:it|they|this|that)\s+(?:is|are|was|were)\b(?!\s+not\b)"),
    # 6) "not just ... . It/They ..."
    ("not-just-sep", SS + r"\s*" + Q + r"?"
     + PRON + r"\b(?:'s|'re|\s+(?:is|are|was|were))?\s+not\s+just\b[^.?!]{0," + str(MAXG) + r"}[.?!]\s*" + Q + r"?"
     + PRON + r"\b(?:'s|'re|\s+(?:is|are|was|were))\b(?!\s+not\b)"),
    # 7) cross-sentence same verb: "didn't V. It V..."
    ("not-period-sameverb", SS + r"[^.?!]*?\b(?:do|does|did)n't\b\s+"
     r"(?:(?:\w+\s+){0,2})([a-z]{3,})\b[^.?!]*[.?!]\s*"
     + PRON + r"\s+\1(?:ed|es|s|ing)?\b"),
    # 8) simple BE: "... isn't ... . It's ..." with reporter-frame guard
    ("simple-be-not-it-be", SS + r"\s*" + Q + r"?"
     r"(?!he\b|she\b|i\b|you\b|we\b)"
     r"(?![^.?!]{0,80}\b(?:knew|know|thought|think|said|says|told|heard|learned)\b[^.?!]{0,40}?\bthat\b)"
     r"[^.?!]{0," + str(MAXG) + r"}?\b" + BE_NEG + r"\b[^.?!]{0," + str(MAXG) + r"}[.;:?!]\s*"
     + Q + r"?it(?:'s|\s+(?:is|are|was|were))\b"),
    # 9) embedded "not just ... ; It/They ..."
    ("embedded-not-just-sep", SS
     + r"[^.?!]{0,80}?\b(?:(?:it|they)\s+(?:is|are)|(?:it's|they're))\s+not\s+just\b"
     r"[^.?!]{0," + str(MAXG) + r"}[.?!]\s*"
     r"(?:(?:it|they)\s+(?:is|are)|(?:it's|they're))\b"),
    # 10) dialogue-aware "You're not just X," <said Y>. "You're Z."
    ("dialogue-not-just", Q + r"?" + PRON + r"(?:'re|'s|\s+(?:are|is|was|were))\s+not\s+just\b[^\"“”']{0," + str(MAXG) + r"}" + Q + r"?\s*"
     r"(?:[^.?!]{0,80}\b(?:said|asked|whispered|muttered|replied|added|shouted|cried)\b[^.?!]{0,80}[.?!]\s*)?"
     + Q + r"?" + PRON + r"(?:'re|'s|\s+(?:are|is|was|were))\s+[*_~]?[a-z]\w*"),
]

COMPILED = [(name, re.compile(pat, re.I)) for name, pat in STAGE1]

QS = "[\"'“”]"
NQ = "[^\"'“”]"
I = re.I
# slop-score's LEMMA_SAME_VERB is left out: it needs lemmas, and on plain
# text it matches any word said twice ("test ... test").
STAGE2 = [
    ("pos-doesnt-verb", QS + r"\s*(?:[Tt]he\s+\w+|[Ii]t|[Tt]hey|[Yy]ou)\s+doesn't\s+VERB[^.!?]*?[.!?]\s*(?:it|they|you|that)\s+[*_~]?(?:VERB|whispers?|reminds?|signals?|tests?|speaks?)", I),
    ("pos-dont-just-verb", QS + r"\s*(?:[Tt]hey|[Yy]ou|[Ii]t)\s+don't\s+just\s+VERB[^.!?]*?[—-]\s*they\s+[*_~]?VERB", I),
    ("pos-gerund-fragment", QS + r"\s*Not\s+just\s+VERB[.!?]\s+[*_~]?VERB[.!?]", 0),
    ("pos-not-adj", r"\bnot\s+(random|passive|simple|normal)[.!?;]\s+(?:[Tt]hey|[Ii]t)\s+(?:were|was|are|is|'re|'s)\s+[*_~]?(intentional|active|complex|different|\w{8,})", I),
    ("pos-dash-verb", r"\b(?:wasn't|weren't|isn't|aren't)\s+just\s+(?:VERB|a\s+\w+)[^-]{0,30}?-\s*(?:it|they)\s+(?:was|were|is|are|'s|'re)\s+[*_~]?(?:VERB|a\s+[*_~]?\w+)", I),
    ("pos-not-just-verb-past", r"\b(?:was|were)\s+not\s+just\s+(?:VERB|a\s+\w+)[.!?]\s+(?:[Ii]t|[Tt]hey)\s+(?:was|were)\s+[*_~]?(?:VERB|a\s+[*_~]?\w+)", I),
    ("pos-colon-verb", r":\s+(?:the\s+\w+|it|they)\s+(?:was|were)\s+not\s+just\s+VERB[.!?]\s+(?:[Ii]t|[Tt]hey)\s+(?:was|were)\s+[*_~]?VERB", I),
    ("pos-isnt-just-verb", QS + r"\s*(?:" + NQ + r"{0,100}?\b)?(?:The\s+\w+|It|They|You)\s+(?:isn't|aren't|wasn't|weren't)\s+just\s+VERB" + NQ[:-1] + r".!?]{0,40}?[—-]\s*(?:it's|they're)\s+[*_~]?VERB", I),
    ("pos-quote-multi-verb", QS + r"\s*" + NQ + r"{0,150}?\b(?:not\s+just|isn't|aren't)\s+(?:VERB|a\s+\w+)" + NQ[:-1] + r".!?]{0,60}?[.!?]\s+(?:" + NQ + r"{0,40}?\b)?(?:It's|They're|You're|That's)\s+[*_~]?(?:VERB|a\s+[*_~]?\w+)", I),
    ("pos-ellipsis-verb", QS + r"\s*" + NQ + r"{0,100}?\b(?:not\s+just|isn't)\s+VERB" + NQ + r"{0,30}?[.…]\s*[.…]\s*(?:they're|it's|you're)\s+[*_~]?VERB", I),
    ("pos-not-noun", QS + r"\s*(?:That's|It's)\s+not\s+(?:a\s+)?(sign|message|warning|pattern|test|phenomenon|one\s+\w+)[.!?]\s+(?:That's|It's)\s+(?:a\s+|\*?all\s+)?[*_~]?(warning|question|language|symbol|test|presence|story|challenge|\w+)", I),
    ("pos-doesnt-verb-emphasis", QS + r"\s*(?:The\s+\w+|It|They)\s+doesn't\s+(?:VERB|react|warn|speak)[.!?]\s+It\s+\*(?:VERB|whispers?|reminds?|signals?)", I),
    ("pos-dash-verb-broad", r"\b(?:wasn't|weren't|isn't|aren't|don't|doesn't)\s+just\s+(?:VERB|(?:the|a)\s+\w+)[^-]{0,40}?-\s*(?:it|they)\s+(?:was|were|is|are|'s|'re)?\s*[*_~]?(?:VERB|(?:the|a)\s+[*_~]?\w+)", I),
    ("pos-ellipsis-broad", QS + r"\s*(?:" + NQ + r"{0,100}?\b)?(?:They're|You're|This)\s+(?:not\s+just|isn't)\s+(?:VERB|a\s+\w+)" + NQ + r"{0,40}?[.…]\s*[.…]\s*(?:they're|it's|you're|this)\s+(?:VERB|a\s+\w+)", I),
    ("pos-not-because", r"\bit's\s+not\s+because\s+[^.!?]{5,60}?[.!?]\s+(?:It's|That's)\s+because\s+[^.!?]{5,60}", I),
    ("pos-gerund-broad", QS + r"\s*Not\s+just\s+VERB[.!?]\s+\*VERB[.!?]?", 0),
    ("pos-quote-verbing", QS + r"\s*(?:You're|They're|It's)\s+not\s+(?:just\s+)?VERB" + NQ[:-1] + r".!?]{0,30}?[.,]\s+" + NQ + r"{0,50}?(?:You're|They're|It's)\s+(?:VERB|waiting)", I),
    ("pos-doesnt-literal", QS + r"\s*(?:The\s+\w+|It|They)\s+doesn't\s+(?:VERB|react|warn|speak|listen)\s*[.!?]\s+It\s+\*\w+\*", I),
    ("pos-dash-noun-swap", r"\b(?:was|were|is|are)\s+not\s+just\s+a\s+\w+[^-]{0,10}?-\s*(?:it|they)\s+(?:was|were|is|are)\s+(?:a\s+)?\*\w+\*", I),
    ("pos-isnt-dash-emphasis", QS + r"\s*(?:The\s+\w+|It|They)\s+(?:isn't|aren't|wasn't|weren't)\s+just\s+(?:VERB|a\s+\w+)[^-]{0,40}?-\s*(?:it's|they're)\s+\*\w+\*", I),
    ("pos-thats-not-noun", QS + r"\s*That's\s+not\s+(?:a\s+)?(?:sign|message|pattern|phenomenon|test|one\s+\w+|\w+)[.!?]\s+(?:That's|It's)\s+(?:a\s+)?\*\w+\*", I),
    ("pos-gerund-emphasis", QS + r"\s*Not\s+just\s+(?:VERB|reacting|dying|\w+ing)[.!?]\s+\*[A-Z]\w+\*", 0),
    ("pos-quote-attribution-verb", QS + r"\s*(?:The\s+\w+|They)\s+(?:are|were|'re)\s+not\s+just\s+VERB,\"\s+" + NQ + r"{0,30}?\.\s+\"They're\s+\*?VERB", I),
    ("pos-isnt-noun", QS + r"\s*(?:This|That|It)\s+isn't\s+just\s+a\s+\w+[.!?]\s+It's\s+(?:a\s+)?\*\w+\*", I),
    ("pos-its-not-just", QS + r"\s*It's\s+not\s+just\s+(?:one\s+)?(\w+)[.!?]\s+It's\s+\*(?:all|every|each|\w+)\*", I),
    ("pos-dash-gerund-obj", QS + r"\s*(?:They're|You're|It's)\s+not\s+just\s+(?:VERB|emitting|dying|\w+ing)\s+(?:a|an|the)\s+\w+[^-]{0,10}?-\s*(?:they're|you're|it's)\s+\*\w+\*", I),
    ("pos-ellipsis-dialogue", QS + r"\s*(?:They're|You're|It's)\s+not\s+just\s+VERB,\"\s+" + NQ + r"{5,40}?\.\s+\"(?:They're|You're|It's)[…\s]+(?:VERB|\w+ing)", I),
    ("pos-semi-noun", r"\b(?:were|was|are|is)\s+not\s+just\s+(?:folklore|\w+);\s+(?:they|it)\s+(?:were|was|are|is)\s+a\s+\w+", I),
    ("pos-isnt-adj-noun", QS + r"\s*(?:" + NQ + r"{0,30}?\b)?(?:this|that|it)\s+isn't\s+just\s+a\s+(?:natural\s+)?\w+[.!?]\s+It's\s+(?:a\s+)?\*\w+\*", I),
    ("pos-dialogue-attr", QS + r"\s*(?:You're|They're|It's|The\s+\w+)\s+(?:(?:are|is|'re|'s)\s+)?not\s+just\s+(?:VERB(?:\s+\w+)?|a\s+\w+),\"\s+" + NQ + r"{3,50}?\.\s+\"(?:You're|They're|It's)\s+(?:a\s+)?\*\w+\*", I),
    ("pos-to-verb-isnt", QS + r"\s*To\s+VERB\s+(?:that\s+)?" + NQ + r"{5,50}?isn't\s+just\s+a\s+\w+[.!?]\s+It's\s+(?:a\s+)?\*\w+\*", I),
    ("pos-i-am-not-semi", r"\bI\s+am\s+not\s+VERB[^;]{5,80}?;\s*it\s+is\b", I),
    ("pos-not-anymore-its", r"\bIt's\s+not\s+[A-Z]\w+\s+anymore[.!?]\s+It's\s+[A-Z]\w+", 0),
    ("pos-aint-simple", r"\b(?:That|This)\s+ain't\s+[^.!?]{3,40}?[.!?]\s+(?:They|It)\s+\w+", I),
]
COMPILED2 = [(name, re.compile(pat, flags), "VERB" in pat) for name, pat, flags in STAGE2]
VERB_TAGS = {"VB", "VBD", "VBG", "VBN", "VBP", "VBZ"}

_NLP = []


def _spacy_tagger():
    """spaCy's tagger as [(start, end, is_verb)], or None without spaCy and
    an English model."""
    if not _NLP:
        try:
            import spacy
            _NLP.append(spacy.load("en_core_web_sm", disable=["parser", "ner", "lemmatizer"]))
        except Exception:  # noqa: BLE001  no model or a broken install: run untagged
            _NLP.append(None)
    nlp = _NLP[0]
    if nlp is None:
        return None
    return lambda text: [(t.idx, t.idx + len(t.text), t.tag_ in VERB_TAGS) for t in nlp(text)]


def verb_stream(text: str, tag=None):
    """(stream, to_raw): text with each verb token replaced by VERB, and a
    function mapping a stream span back to a raw span. None without a
    tagger. `tag` is for tests; it returns [(start, end, is_verb)]."""
    tag = tag or _spacy_tagger()
    if tag is None:
        return None
    out, marks, pos = [], [], 0  # marks: (stream_offset, raw_offset)
    for a, b, verb in tag(text):
        if not verb:
            continue
        out.append(text[pos:a])
        marks.append((sum(map(len, out)), a))
        out.append("VERB")
        pos = b
        marks.append((sum(map(len, out)), b))
    out.append(text[pos:])
    stream = "".join(out)

    def to_raw(i: int) -> int:
        shift = 0
        for s_off, r_off in marks:
            if s_off > i:
                break
            shift = r_off - s_off
        return min(len(text), i + shift)

    return stream, to_raw


def stage2(text: str, tag=None):
    """yield (name, raw_start, raw_end) for stage 2 matches in text."""
    vs = verb_stream(text, tag)
    for name, rx, needs_verb in COMPILED2:
        if vs is None:
            if needs_verb:
                continue
            for m in rx.finditer(text):
                yield name, m.start(), m.end()
        else:
            stream, to_raw = vs
            for m in rx.finditer(stream):
                yield name, to_raw(m.start()), to_raw(m.end())

# our own scaffold rules that describe the same construction
OUR_CONTRAST_RULES = {"scaffold-isnt", "scaffold-semicolon", "trailing-not", "negative-parallelism",
                      "not-so-much", "no-longer-but", "reflexive-comparison"}

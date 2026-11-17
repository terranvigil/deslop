#!/usr/bin/env python3
"""measure the words and phrases our drafts over-use, against human text.

    scripts/fingerprint.py <drafts_dir> <human_dir> [--top N] [--write]

the slop-forensics method (Sam Paech, MIT): count words, and bigrams and
trigrams made only of content words, in both corpora; drop stopwords and
numbers; rank by how much more often each appears in the drafts than in
the human text, per million words, with add-one smoothing. a term needs at
least 3 uses in 2 or more drafts. prints a JSON layer in the format of
skill/scripts/deslop/data/personal.json; --write saves it as
data/fingerprint.json, which the detector merges after rules.py. read the
list before writing it: names and topic words from the drafts belong out.
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "skill", "scripts", "deslop", "data", "fingerprint.json")
STOP = set("""a about above after again against all also am an and any are as at be because been before being below
between both but by can could did do does doing down during each few for from further had has have having he her here
hers herself him himself his how i if in into is it its itself just me more most my myself no nor not now of off on once
only or other our ours ourselves out over own same she should so some such than that the their theirs them themselves
then there these they this those through to too under until up very was we were what when where which while who whom
why will with would you your yours yourself yourselves one two three new use used using get gets got make makes made
way ways also like""".split())
TOKEN = re.compile(r"[a-z][a-z'-]*[a-z]|[a-z]")


def counts(paths: list[str]) -> tuple[collections.Counter, collections.Counter, int]:
    """(term counts, documents per term, total words) for words, bigrams, trigrams."""
    terms, docs, total = collections.Counter(), collections.Counter(), 0
    for p in paths:
        with open(p, encoding="utf-8", errors="replace") as fh:
            toks = TOKEN.findall(fh.read().lower())
        total += len(toks)
        seen = set()
        for n in (1, 2, 3):
            for i in range(len(toks) - n + 1):
                gram = toks[i:i + n]
                if any(t in STOP for t in gram):
                    continue
                term = " ".join(gram)
                terms[term] += 1
                seen.add(term)
        docs.update(seen)
    return terms, docs, total


def files(d: str) -> list[str]:
    return sorted(glob.glob(os.path.join(d, "**", "*.md"), recursive=True) + glob.glob(os.path.join(d, "**", "*.txt"), recursive=True))


def rank(drafts: list[str], human: list[str], top: int) -> dict:
    dt, dd, dn = counts(drafts)
    ht, _, hn = counts(human)
    scored = []
    for term, c in dt.items():
        if c < 3 or dd[term] < 2:
            continue
        ratio = ((c + 1) / (dn + 1)) / ((ht[term] + 1) / (hn + 1))
        if ratio > 1:
            scored.append((ratio, term))
    scored.sort(reverse=True)
    out = {"words": {}, "phrases": {}}
    for ratio, term in scored[:top]:
        out["phrases" if " " in term else "words"][term] = f"over-used in our drafts ({ratio:.0f}x the human rate); say the concrete thing"
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    top = int(argv[argv.index("--top") + 1]) if "--top" in argv else 60
    if "--top" in argv:
        args.remove(argv[argv.index("--top") + 1])
    if len(args) != 2:
        print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
        return 2
    drafts, human = files(args[0]), files(args[1])
    if len(drafts) < 2 or not human:
        print(f"fingerprint: need 2+ drafts and some human text, have {len(drafts)} and {len(human)}", file=sys.stderr)
        return 2
    out = json.dumps(rank(drafts, human, top), indent=2) + "\n"
    if "--write" in argv:
        with open(OUT, "w", encoding="utf-8") as fh:
            fh.write(out)
        print(f"wrote {os.path.relpath(OUT, ROOT)}")
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""import the plain-language "use simple words and phrases" table.

    scripts/import_plain_words.py <plainlanguage.gov checkout>

reads _pages/guidelines/words/use-simple-words-phrases.md from a checkout
of https://github.com/GSA/plainlanguage.gov (public domain in the US, CC0
elsewhere) and writes skill/scripts/deslop/data/plain-words.json. the
detector turns each entry into an advisory suggestion: listed, never
counted. entries that list several forms on one side ("utilize,
utilization") become one entry per form; an entry whose forms aren't
single words ("this activity, command") or that isn't a word at all
("/ (slash)") is skipped.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = os.path.join("_pages", "guidelines", "words", "use-simple-words-phrases.md")
OUT = os.path.join(ROOT, "skill", "scripts", "deslop", "data", "plain-words.json")
SOURCE = "https://github.com/GSA/plainlanguage.gov/blob/main/" + TABLE.replace(os.sep, "/")
# entries whose suggestion fits only the legal sense ("said document",
# "such notice") or whose plain form is a technical term in our docs
SKIP = {"such", "some", "said", "it is", "there is", "there are", "type", "parameters"}


def parse(md: str) -> dict[str, str]:
    out = {}
    for line in md.split("\n"):
        m = re.match(r"^\s*([^|]+?)\s*\|\s*([^|]+?)\s*$", line)
        if not m or line.startswith("--") or "Don" in line:
            continue
        left, right = (x.replace("**", "").strip() for x in m.groups())
        forms = [f.strip() for f in left.split(",")]
        if not re.fullmatch(r"[a-z][a-z ]*[a-z]", forms[0]) or (len(forms) > 1 and any(" " in f for f in forms)):
            continue
        hint = "omit it" if right == "(omit)" else right
        for f in forms:
            if f not in SKIP:
                out[f] = hint
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    with open(os.path.join(argv[0], TABLE), encoding="utf-8") as fh:
        words = parse(fh.read())
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump({"source": SOURCE, "license": "public domain (US), CC0 1.0 elsewhere", "words": words}, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(f"wrote {len(words)} entries to {os.path.relpath(OUT, ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

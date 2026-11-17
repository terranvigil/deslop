#!/usr/bin/env python3
"""per-document distributions of the shape metrics, written to
skill/scripts/deslop/data/baseline-rates.json.

    scripts/baseline_rates.py

reads two local corpora that aren't checked in: the author's own writing
(everything under voice/ except human-baseline/ and unverified/) and the
pre-LLM human corpus (voice/human-baseline/). only documents of 300 words
or more count. the soft checks and the eval's sentence-length check read
the result; rerun it when either corpus changes and commit the JSON.
pos_templates_per_token stays null unless the optional `diversity`
package is installed.
"""
import glob
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skill", "scripts"))

from deslop import metrics as M  # noqa: E402
from deslop.text import Doc  # noqa: E402

VOICE = os.path.join(ROOT, "voice")
OUT = os.path.join(ROOT, "skill", "scripts", "deslop", "data", "baseline-rates.json")
KEYS = ("nominalizations_per_1k", "paragraph_cv", "short_sentence_share", "sentence_sd", "pos_templates_per_token")


def corpus(name: str) -> list[str]:
    files = glob.glob(os.path.join(VOICE, "**", "*.md"), recursive=True) + glob.glob(os.path.join(VOICE, "**", "*.txt"), recursive=True)
    human = os.path.join(VOICE, "human-baseline") + os.sep
    skip = (os.path.join(VOICE, "unverified") + os.sep, os.path.join(VOICE, "README.md"))
    if name == "human":
        return sorted({os.path.realpath(f) for f in files if f.startswith(human)})
    return sorted({os.path.realpath(f) for f in files if not f.startswith(human) and not f.startswith(skip)})


def summarize(vals: list[float]) -> dict | None:
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    q = lambda p: vals[min(len(vals) - 1, round(p * (len(vals) - 1)))]  # noqa: E731
    mean = sum(vals) / len(vals)
    std = math.sqrt(sum((v - mean) ** 2 for v in vals) / len(vals))
    return {"files": len(vals), "p5": q(0.05), "p50": q(0.5), "p95": q(0.95), "mean": round(mean, 3), "std": round(std, 3)}


def main() -> int:
    if not os.path.isdir(VOICE):
        print("baseline_rates: voice/ not present (local corpus, not checked in)", file=sys.stderr)
        return 1
    out = {"note": "per-document shape metrics over documents of 300+ words. "
                   "Regenerate with scripts/baseline_rates.py when a corpus changes."}
    for name in ("author", "human"):
        rows = []
        for f in corpus(name):
            with open(f, encoding="utf-8", errors="replace") as fh:
                d = Doc(fh.read())
            if d.words() >= 300:
                rows.append(M.compute(d.prose_blocks, d.prose))
        out[name] = {k: summarize([r[k] for r in rows]) for k in KEYS}
        print(f"{name}: {len(rows)} documents")
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    print(f"wrote {os.path.relpath(OUT, ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

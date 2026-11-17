#!/usr/bin/env python3
"""check one eval output (a revised fixture or a generated page).

    scripts/eval_output.py <file>

passes when the checker finds no cluster and no P0 finding, its counted
findings per 1k words stay at or under the human corpus's false-positive
rate, and the share of sentences under 7 words and the spread of sentence
lengths sit inside the author's own range. a nonzero finding count is
fine. exit 0 on pass, 1 on fail, 2 on a usage error.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skill", "scripts"))

from deslop.detect import Detector  # noqa: E402

HUMAN = os.path.join(ROOT, "skill", "evals", "baseline", "human-baseline.json")
RATES = os.path.join(ROOT, "skill", "scripts", "deslop", "data", "baseline-rates.json")


def check(src: str, human_rate: float, author: dict) -> list[str]:
    det = Detector(src).run()
    m, fails = det.metrics, []
    if m["clusters"]:
        fails.append("clusters at lines " + ", ".join(str(c["line"]) for c in m["clusters"]))
    if m["p0"]:
        fails.append(f"{m['p0']} P0 finding(s): " + ", ".join(sorted({f.rule for f in det.counted if f.tier == 'p0'})))
    if m["findings_per_1k"] > human_rate:
        fails.append(f"{m['findings_per_1k']} counted findings per 1k words, human corpus {human_rate}")
    share, sd = m["short_sentence_share"], m["sentence_sd"]
    band = author.get("short_sentence_share")
    if share is not None and band:
        lo, hi = band["mean"] - 2 * band["std"], band["mean"] + 2 * band["std"]
        if not lo <= share <= hi:
            fails.append(f"{share:.0%} of sentences under 7 words, author range {max(0, lo):.0%} to {hi:.0%}")
    floor = (author.get("sentence_sd") or {}).get("p5")
    if sd is not None and floor and sd < floor:
        fails.append(f"sentence-length sd {sd}, author p5 {floor}")
    return fails


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
        return 2
    with open(argv[0], encoding="utf-8", errors="replace") as fh:
        src = fh.read()
    with open(HUMAN, encoding="utf-8") as fh:
        human_rate = min(r["rate_per_1k"] for r in json.load(fh)["rates"].values())
    with open(RATES, encoding="utf-8") as fh:
        author = json.load(fh)["author"]
    fails = check(src, human_rate, author)
    for f in fails:
        print("FAIL " + f)
    print("pass" if not fails else f"{len(fails)} check(s) failed")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

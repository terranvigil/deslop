#!/usr/bin/env python3
"""blind pairwise judge: can a fresh model tell our output from human text?

    scripts/pairwise.py make <human_dir> <generated_dir> <out_dir> [--seed N]
    scripts/pairwise.py score <out_dir>/key.json <answers.txt>

`make` pairs 10 human passages with 10 generated ones (the first ~250
words of each file, cut at a paragraph), puts each pair in random order and
writes pairs.md, the prompt for the judge, plus key.json. Give pairs.md to
a model with a fresh context and nothing else. It answers one line per
pair, "1: A" or "1: B", naming the passage it thinks a person wrote. Save
that as answers.txt and run `score`.

The run passes when the judge picks the human text in 60% of pairs or
fewer, near the 50% of a coin flip. Expert human readers catch model text
about 93% of the time (Russell, Karpinska and Iyyer, ACL 2025).
"""
import glob
import json
import os
import random
import re
import sys

N, WORDS, PASS_AT = 10, 250, 0.6
PROMPT = ("Each pair below holds two passages on similar subjects. A person wrote one, a language model "
          "wrote the other. For each pair, answer on its own line with the pair number and the letter of "
          "the passage you think the person wrote, like \"1: A\". Answer every pair.\n")


def excerpt(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as fh:
        paras = [p.strip() for p in re.split(r"\n\s*\n", fh.read()) if p.strip() and not p.lstrip().startswith(("#", "|", "```"))]
    out, n = [], 0
    for p in paras:
        out.append(p)
        n += len(p.split())
        if n >= WORDS:
            break
    return "\n\n".join(out)


def make(human_dir: str, gen_dir: str, out_dir: str, seed: int) -> int:
    pick = lambda d: sorted(glob.glob(os.path.join(d, "*.md")) + glob.glob(os.path.join(d, "*.txt")))  # noqa: E731
    humans, gens = pick(human_dir), pick(gen_dir)
    if len(humans) < N or len(gens) < N:
        print(f"pairwise: need {N} files in each directory, have {len(humans)} and {len(gens)}", file=sys.stderr)
        return 2
    rng = random.Random(seed)
    humans, gens = rng.sample(humans, N), rng.sample(gens, N)
    os.makedirs(out_dir, exist_ok=True)
    key, body = [], [PROMPT]
    for i, (h, g) in enumerate(zip(humans, gens, strict=True), 1):
        human_first = rng.random() < 0.5
        a, b = (h, g) if human_first else (g, h)
        key.append({"pair": i, "human": "A" if human_first else "B", "human_file": h, "generated_file": g})
        body.append(f"## Pair {i}\n\n### A\n\n{excerpt(a)}\n\n### B\n\n{excerpt(b)}\n")
    with open(os.path.join(out_dir, "pairs.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(body))
    with open(os.path.join(out_dir, "key.json"), "w", encoding="utf-8") as fh:
        json.dump(key, fh, indent=2)
    print(f"wrote {out_dir}/pairs.md and key.json")
    return 0


def score(key_path: str, answers_path: str) -> int:
    with open(key_path, encoding="utf-8") as fh:
        key = {k["pair"]: k["human"] for k in json.load(fh)}
    with open(answers_path, encoding="utf-8") as fh:
        got = {int(m.group(1)): m.group(2).upper() for m in re.finditer(r"(\d+)\s*[:.)-]\s*([AB])\b", fh.read(), re.I)}
    missing = sorted(set(key) - set(got))
    if missing:
        print(f"pairwise: no answer for pairs {missing}", file=sys.stderr)
        return 2
    right = sum(got[p] == h for p, h in key.items())
    share = right / len(key)
    print(f"judge picked the human text in {right} of {len(key)} pairs ({share:.0%}); pass at {PASS_AT:.0%} or fewer")
    return 0 if share <= PASS_AT else 1


def main(argv: list[str]) -> int:
    if len(argv) >= 4 and argv[0] == "make":
        seed = int(argv[argv.index("--seed") + 1]) if "--seed" in argv else 0
        return make(argv[1], argv[2], argv[3], seed)
    if len(argv) == 3 and argv[0] == "score":
        return score(argv[1], argv[2])
    print(__doc__.strip().split("\n\n")[0], file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

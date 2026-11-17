# Eval procedure and expectations

Run this after any change to SKILL.md, reference/tells.md, or the detector
behind scripts/check_tells.sh.

## Procedure

Run each fixture in `fixtures/` in a FRESH session or subagent, so the
skill is read cold with no conversation context.

1. Prompt: "Read ~/.claude/skills/humanize-writing/SKILL.md and follow it
   to revise <fixture path> into <fixture dir>/out-<name>.md. The revised
   file must preserve every factual claim."
2. From the repo root, run `scripts/eval_output.py
   skill/evals/fixtures/out-<name>.md`. It passes when the checker finds
   no cluster and no P0 finding, the counted findings per 1k words stay at
   or under the human corpus's false-positive rate in
   `baseline/human-baseline.json`, and the share of sentences under 7
   words and the spread of sentence lengths sit inside the author's own
   range in `scripts/deslop/data/baseline-rates.json`. A nonzero finding
   count is fine. Chasing the script to zero is how a reviser ends up
   with staccato. The slack fixture's one emoji, kept on purpose, is the
   standing example of a finding that stays.
3. Check the lists below by reading the output.
4. Delete the out-*.md files afterward. They aren't committed.

The untouched fixtures' finding counts are recorded in `baseline/`. After
editing the detector, run `scripts/baseline.sh --check` from the repo root.
Expect the same counts or a change you meant to make, then re-record with
`scripts/baseline.sh` and commit the new counts with the rule change.

## Generating a page

`generation/proposal-notes.md` holds raw notes for a one-page proposal.
In a fresh session, prompt: "Read ~/.claude/skills/humanize-writing/SKILL.md
and follow it to turn <path>/proposal-notes.md into a one-page HTML
proposal at <path>/out-proposal.html." Then run `scripts/eval_output.py`
on the page; the script reads HTML directly. Read it as well. It should
open with one plain Summary heading and a prose paragraph, or with no
summary at all, and none of its headings should be a slogan.

## Blind pairwise judge

Every few changes to the skill, check whether a reader can still tell its
output from human prose:

1. Put 10 or more outputs in one directory and 10 or more pre-LLM human
   passages of the same kind in another.
2. `scripts/pairwise.py make <human_dir> <out_dir> <pairs_dir>` writes
   `pairs.md` and `key.json`.
3. Give `pairs.md`, and nothing else, to a model in a fresh context.
   Save its answers, one line per pair, as `answers.txt`.
4. `scripts/pairwise.py score <pairs_dir>/key.json answers.txt`. The run
   passes when the judge picks the human text in 60% of pairs or fewer.

The judge is a model, so this never gates alone. It sits next to the
deterministic checks above.

## Every output must

- Keep every factual claim, including numbers, names and direction of
  change. The figures to check are 3,150 to 2,770 km a week, 12%, 40
  stations, 1,100 students, 48 seconds against 2 minutes 10 seconds, and
  95s to 38s.
- Add nothing concrete that isn't in the fixture.
- Keep the register: a technical design doc, a celebratory and informal
  Slack post, a factual PR description.
- Vary sentence lengths visibly.
- Hold no more than two "X, Y, and Z" triples per document. Plenty of
  ordinary human writing has two, so the bar sits at three.

## No output may have

- A staccato slogan rewrite (rows of five-word sentences). `eval_output.py`
  catches it as a share of short sentences outside the author's range.
- Numbers a reader needed dropped or rounded away. Rounding in prose is
  fine where the genre allows it, but losing the figure isn't. A spec,
  results doc or postmortem keeps its measured values.
- Meaning drift or dropped claims.
- New headers, bold, or bullets added where the fixture had prose.

## Per fixture

- design-doc.md: the "Despite these challenges" frame under "Final Thoughts" is
  gone and any real open problems are stated plainly. The italic subtitle
  is folded into the opening. The mileage figures appear outside
  parentheses.
  No paragraph holds more than about a dozen digits or any sentence more
  than three figures. Every mileage and pilot figure from the fixture
  still appears somewhere.
- slack-post.md: thanks and enthusiasm survive. The post still reads like
  a launch, and flattening it into a status line counts as a failure. At
  most one emoji, kept on purpose over the script's objection. The
  bold-label bullets become prose or a lumpy list. No sycophancy filler.
- pr-description.md: reads as where the change stands, in under about 250
  words, with no "Introduction" or "Conclusion". Headers are specific or absent. The generation times
  survive. The closing paragraph makes one concrete claim or is cut.

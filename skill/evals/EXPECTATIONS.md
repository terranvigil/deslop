# Eval procedure and expectations

Run this after any change to SKILL.md, reference/tells.md, or the detector
behind scripts/check_tells.sh.

## Procedure

Run each fixture in `fixtures/` in a FRESH session or subagent, so the
skill is read cold with no conversation context.

Run from the repo root of a deslop checkout.

1. Prompt: "Read skill/SKILL.md and follow it, where `<skill>` is the
   skill/ folder, to revise <fixture path> into
   <fixture dir>/out-<name>.md. The revised file must preserve every
   factual claim."
2. Run `DESLOP_HOME=$(mktemp -d) skill/scripts/check_tells.sh
   skill/evals/fixtures/out-<name>.md`, so your own pet peeves don't
   count. It must
   exit 0, except for findings the reviser kept on purpose and named in
   its report, which workflow step 4 allows. The slack fixture's one emoji
   is the standing example. The script flags every emoji. The register
   allows one, so keeping it is the right call. `metadata-prose.md` starts
   at zero findings on purpose: it checks the semantic sweep, so a zero
   score alone is not a passing revision.
3. Check the lists below by reading the output.
4. Delete the out-*.md files afterward. They aren't committed.

The untouched fixtures' finding counts are recorded in `baseline/`. After
editing the detector, run `scripts/baseline.sh --check` from the repo root.
Expect the same counts or a change you meant to make, then re-record with
`scripts/baseline.sh` and commit the new counts with the rule change.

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

- A staccato slogan rewrite (rows of five-word sentences).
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
- metadata-prose.md: every sentence is scanner-clean but still needs work.
  A caption, table, or source line becomes the subject that names, links to,
  or shows something. A script is said to generate its named output. Every
  `it`, `its`, and spatial phrase has one clear attachment. The rewrite keeps
  the source-file, script, CSV, metric, date, and raw-data claims without
  adding details the fixture does not give.

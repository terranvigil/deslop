<!-- Part of the humanize-writing skill. -->

# Maintaining the skill

Logging works from any install, where `<skill>` is the skill's base
directory. Everything after it happens in a checkout of
[terranvigil/deslop](https://github.com/terranvigil/deslop), with paths from
the repo root. An update replaces an installed copy (a personal skill or
the originlab plugin), so changes made there are lost.

## Logging accepted rewrites

Log what you accepted, only if the environment has
`DESLOP_LOG_TRIPLES=1`. Check with `echo $DESLOP_LOG_TRIPLES` and skip
this step otherwise. For each rewrite you kept (leaving out ones you
reverted or the user rejected), run:
`<skill>/scripts/log_triple.py --rule <id> --layer <layer> --original "<span>" --rewrite "<new text>" --score-before <N> --score-after <N>`
using the finding's `rule` and `layer` from the JSON and the
document's `metrics.score` before and after your edits. On a dense
document, log one representative triple per distinct rule id instead
of one per instance. The log goes to `~/.claude/deslop/logs/triples.jsonl`
(or `$DESLOP_HOME/logs/`). It's local training data for a rewrite
judge.

## Improving the skill

This skill is meant to grow. When the user corrects the same thing twice,
that's a rule. Route it:

- **Mechanically scannable** (a word, phrase, punctuation mark, or
  formatting pattern a regex can catch): add it to the detector
  (`skill/scripts/deslop/rules.py`), not to SKILL.md.
- **Judgment call** (structure, tone, rhythm): add a short entry with a
  before/after pair to `skill/reference/tells.md`, or a line to
  `skill/reference/checklist.md` if it's universal.

Don't leave a rule you keep overriding. Fix it or delete it. After changing
SKILL.md, the script, or the catalog, run the eval in
`skill/evals/EXPECTATIONS.md`. Tell the user in one line what changed. Ask before
loosening or removing a rule, though small additive tweaks don't need
permission.

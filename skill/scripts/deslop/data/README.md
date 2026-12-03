# Config layers

Merged at runtime in this order, later wins: `rules.py` (curated), then
`fingerprint.json`, then the shipped `personal.json` (an empty template),
then the user's own `personal.json` in `~/.claude/deslop/` (or
`$DESLOP_HOME`). `fingerprint.json` holds a word list measured from current
Claude output. All three JSON layers are optional. A user file that doesn't
parse, or isn't a map of words and phrases to fix hints, is
skipped with a warning. Every layer has `words` and `phrases` objects that
map a term to its fix hint.

# Using the detector in other repos

Once the skill is installed, any repo can already ask Claude to humanize
a doc. This page covers running the detector by itself, the way
you'd run a linter: on the prose a branch or commit changed, with a
per-repo config for project jargon.

The commands need Python 3.10 or newer. The script finds one on its own.
Set `DESLOP_PYTHON` if it picks the wrong one.

`SKILL` below is the skill's folder. A personal install keeps it at
`~/.claude/skills/humanize-writing`. The originlab plugin keeps it in a
plugin cache folder named after the version, which changes on every
update. This finds either one. For the plugin it reads the user-scope
install from Claude Code's list of installed plugins, and it turns a
Windows path's backslashes into forward slashes:

```bash
SKILL=~/.claude/skills/humanize-writing
[ -d "$SKILL" ] || SKILL=$(awk -F'"' '/"scope"/ {s = $4} /"installPath"/ && s == "user" {gsub(/\\\\/, "/", $4); print $4}' \
  ~/.claude/plugins/installed_plugins.json 2>/dev/null |
  while IFS= read -r p; do [ -d "$p/skills/humanize-writing" ] && echo "$p/skills/humanize-writing"; done | tail -n 1)
[ -n "$SKILL" ] || echo "humanize-writing is not installed" >&2
```

## Commands

```bash
CT=$SKILL/scripts/check_tells.sh
$CT README.md                  # every finding in one file
$CT --json README.md           # spans, rule ids, severity, fix scope, metrics
$CT --diff old.md new.md       # what new.md added, plus dropped facts
$CT --changed                  # new findings in Markdown changed since main
$CT --changed HEAD             # ... since the last commit
$CT --strict --changed main    # exit 1 if any new finding is severity 3
$SKILL/scripts/fact_lock.py old.md new.md  # dropped numbers, dates, URLs, quotes only
```

`--changed` diffs against the merge-base of the base and `HEAD`, reads
each file from the working tree, and includes untracked files. A file
that didn't change prints nothing. So does a file whose edit added no
new tells, even if it has old ones. It exits 0 unless `--strict` is set.

"New" uses the same comparison as `--diff`: a finding matches the old
version when its rule and matched text agree, so rewording the sentence
around an old "robust" doesn't re-report it. Findings with no matched text
(paragraph rhythm, no hedges, flat rhythm) count as new only when the rule
fires more times than it did before.

## .deslop.json

Put it at the repo root. For each file it checks, the detector looks in
the file's directory and each parent up to the git root, and uses the
first `.deslop.json` it finds. So `docs/.deslop.json` can allow extra
jargon for the docs. `ignore` and `include` are read from the root file
only.

```json
{
  "allow":   ["gates", "gating"],
  "disable": ["authorless"],
  "ignore":  ["CHANGELOG.md", "vendor/", "docs/archive/*"],
  "include": ["*.md", "*.markdown"]
}
```

- `allow`: words and phrases that are real terms in this project. It
  silences `word:`, `phrase:`, `overused:` and `llm-adverb:` findings for
  exactly those terms. List each inflection you use.
- `disable`: rule ids (`comma-and-clause`) or whole families (`contrast`).
  `--json` output shows every finding's rule id.
- `ignore`, `include`: which files `--changed` looks at. Globs match the
  repo-relative path, and `*` crosses directories. An entry ending in `/`
  is a directory prefix. A file named on the command line is always
  checked.

Unknown keys print a warning, which catches typos.

## Pre-commit hook

Advisory: it prints new findings and never blocks the commit. Save as
`.git/hooks/pre-commit` and `chmod +x` it:

```sh
#!/bin/sh
skill="$HOME/.claude/skills/humanize-writing"
[ -d "$skill" ] || skill=$(awk -F'"' '/"scope"/ {s = $4} /"installPath"/ && s == "user" {gsub(/\\\\/, "/", $4); print $4}' \
  "$HOME/.claude/plugins/installed_plugins.json" 2>/dev/null |
  while IFS= read -r p; do [ -d "$p/skills/humanize-writing" ] && echo "$p/skills/humanize-writing"; done | tail -n 1)
ct="$skill/scripts/check_tells.sh"
if [ ! -x "$ct" ]; then
  echo "pre-commit: humanize-writing not installed, prose check skipped" >&2
  exit 0
fi
exec "$ct" --changed HEAD
```

Add `--strict` before `--changed` to block on severity 3. The hook reads
the working tree, not the index, so it also sees unstaged edits.

## GitHub Actions

`deslop-check.yml` next to this file is a workflow template. Copy it to
`.github/workflows/`. It checks out `terranvigil/deslop` next to your
code and runs the detector on the changed files. For a private fork, add
`token: ${{ secrets.YOUR_TOKEN }}` to that checkout step. It runs the
latest deslop, which can differ from the copy your editor uses. To match
an installed version, set `ref:` on that checkout to the same commit. The workflow is
advisory. To make it fail the build, edit the last line to add `--strict`.

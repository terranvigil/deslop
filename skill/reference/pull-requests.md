<!-- Part of the humanize-writing skill. `<skill>` is the skill's base directory. -->

# Pull requests

A PR description is for a reviewer deciding what to look at, and anyone on
the team should be able to follow it. It says where the change stands, not
how it got there. These rules override "never drop a fact" for PR
descriptions: cutting history and surplus figures is the point, so name
what you cut in the report line.

- **Current state only.** What the change does, why it's needed, how it
  was tested, and what a reviewer has to know. No bisect story, no review
  rounds, no "initially we tried". The commits hold the history.
- **Story first, details last.** Same shape as a ticket. Open with the
  symptom a user or operator sees. A feature PR, one whose ticket is a
  Feature, opens instead with the ticket's user story, copied word for word
  as the first line under the Summary heading. The need it answers follows.
  Then, in plain terms, say how the
  system works, what went wrong and what the change does, naming things
  by what they do. Short Testing and Depends on or Not in this PR
  sections follow when they apply. File and function names, config keys,
  counts and commands go in a Details list at the end. A story paragraph
  or a bullet full of `code` references reads as a changelog, so move the
  identifiers down.
- **Short.** The story and its sections fit on one screen, under about
  250 words. The Details list doesn't count toward that.
- **Plain words.** Spell out or skip jargon a teammate from another area
  wouldn't know.
- **Few figures.** Keep the one or two a reviewer acts on, like tests
  passing or the headline result, in the story. The rest go in Details.
  Per-run tables and logs go in a linked doc or nowhere.
- **Audit every open item.** For each "open", "todo", "known gap" or
  "follow-up" item, fix it in this PR if you can. Drop it if it's a process
  step such as a deploy or moving a card. If it's real follow-up work, it
  needs a ticket: link the id, or ask the author before filing one. A
  limitation that describes how the code behaves stays, in one line, with
  its ticket if there's follow-up. Never leave an untracked TODO.
- **Keep** the dependency or stacking note, any risk to other callers, and
  what wasn't tested.
- **Deslop what the PR adds too**: the code comments and the Markdown
  docs, not only the description. Comments follow the repo's rules (often
  no history or dates in code), so trim a comment to what the code does and
  why.

Run the description through `<skill>/scripts/check_tells.sh --pr <file>`, which adds a word
budget, history phrases, number density, results tables, untracked open
items and code-dense story paragraphs to the usual checks. A section
headed Details is left out of the budget, the density and the code count. For the rest of the PR:

- `c=$(mktemp) && <skill>/scripts/diff_comments.py <base> > "$c"`, then
  `<skill>/scripts/check_tells.sh "$c"`, checks the comments the branch
  adds. The temp file keeps the output out of the repo, where `--changed`
  would count it as a changed doc.
- `<skill>/scripts/check_tells.sh --changed <base>` checks the Markdown files it changes.

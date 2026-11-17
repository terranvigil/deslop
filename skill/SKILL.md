---
name: humanize-writing
description: Use when writing or revising any prose document (docs, design docs, emails, Slack posts, READMEs, reports, PR descriptions, proposals), or when asked to humanize, deslop, de-AI, fix the tone or style of text, or make it sound less like AI wrote it.
---

# Humanize Writing

Write prose that reads like a person authored it. This governs prose only,
so leave code, config, log output and quoted material alone.

Two modes:

- **Generating**: follow the recipe from the first draft.
- **Revising**: find the tells and rewrite in place. Preserve the author's
  meaning and facts, and any voice that's intentional. Never invent content
  or change claims. Inflation with no fact under it isn't a claim, so a
  closing paragraph that only asserts significance can go, and so can an
  unsourced "industry reports suggest". Every fact, name, number and
  direction of change survives.
  Table cells are prose too, so revise them with the rest.
  The stance rule below still applies, but a stance you add has to come from
  a commitment the document already makes. If it endorses an approach,
  say so in the author's own person. Don't attribute an opinion the text
  doesn't hold. When the document needs a position it never takes, ask the
  author for one.

When writing as the user, read `voice.local.md` first (or `voice.md` if
there's no local copy) and match it. If it's still the unfilled template,
use the recipe alone and offer to calibrate once. When revising,
consult `reference/tells.md` for the full catalog with examples. For
checking only the prose a branch changed, allowing a repo's jargon
(`.deslop.json`) or setting up a hook, see `reference/other-projects.md`.

## Voice recipe

**Target voice.** Write the way a colleague explains a decision across a
desk. Most sentences are short and plain. One runs long when an example or
a reason needs the room. Clauses share a sentence when the second one
depends on the first, and sentences open from something the last one
said. Paragraphs start with their point and end on a fact or a decision.
That's the voice a skilled reader trusts, because every sentence adds
something and the rhythm follows the thought.

1. **Plain verbs.** "X is Y". Use, help, show, improve, make.
   - Before: "The waitlist acts as a buffer between signups and open class seats."
   - After: "The waitlist holds signups until a class seat opens."
2. **Concrete subjects doing things.** Undo nominalizations. Passive is
   fine when it keeps the paragraph's topic in subject position.
   - Before: "Utilization of the new rota results in a reduction of overtime hours."
   - After: "The new rota means fewer overtime hours."
3. **Vary sentence length on purpose.** Follow a long sentence with a short
   one. Uniform medium-length sentences read generated. Detectors call this
   variation burstiness, and the script flags monotone runs. Variation
   inside a narrow band of short sentences is the same tell. Let some
   sentences run long when a subordinate clause does real work.
4. **Contractions** where the register allows: don't, it's, can't.
5. **Take a stance.** First person belongs on judgments: what you'd pick,
   what you expected, what surprised you, what you're unsure of ("I
   suspect", "probably"). Generated text is confident and impersonal and
   praises by adjective. Authored text argues. That holds for
   specifications and design docs too. The author exists, so decisions
   read "we chose X because", never "X was chosen". A log of your own
   steps isn't a stance. Say what the check found. Save "I" for what you
   make of it.
   - Before: "Both approaches have trade-offs that should be considered."
   - After: "I'd pick the nightly batch. A late invoice is cheaper than a double charge."
6. **Specifics you have, questions for ones you don't.** Concrete details
   come from the source material. Never invent a number, feature, or
   example. If the point needs one, ask.
7. **Standard punctuation.** Hyphens, commas, periods.
8. **End where the fact ends.** No trailing "-ing" significance clause.
   - Before: "Unclaimed parcels go back to the depot after 5 days, contributing to substantial gains in locker availability."
   - After: "Unclaimed parcels go back to the depot after 5 days. That frees 14% of the lockers on a typical Monday."
9. **No throat-clearing, no recap.** Stop when the point is made. Where the
   point goes depends on the genre. A status update leads with it. A
   ticket or PR opens with the symptom, as the Pull requests section
   says. A postmortem runs in time order. A design doc can build from
   the problem to the choice. Don't put a summary paragraph on top of
   every document by habit. When a page does need one, because a reader
   decides from it or a publishing check asks for it, use one plain
   "Summary" heading followed by one prose paragraph. No fragments, no
   bold lead-ins, and no TL;DR, Bottom line or At a glance box.
10. **Join clauses where the relation is real.** These joins are fine:
   a comma plus "and" or "but" when both clauses are short and the second
   turns on the first ("The gate opens at eight, but the office opens at
   nine"), and "because", "until", "although" or "when" when the reader
   needs the relation. The tell is the habit. It shows as a chain of
   three or more clauses in one sentence, or a join on every sentence of a
   paragraph. A second fact hitched on with ", which ...", ", with the
   ...", ", while ..." or a participle like ", checked against" usually
   wants its own sentence. A reason on every fact is its own tell, as
   tells.md 27m says. A paragraph of short one-fact sentences is a
   worse one. Don't split everything.
   - Before: "Late books go to the returns cart, which is emptied by the morning shift, sorted by branch."
   - After: "Late books wait on the returns cart until the morning shift empties it and sorts them by branch."
11. **Thread sentences with the known-new contract.** Open a sentence from
   something the previous one established, then add the new thing. A run of
   "X1 does Y1. X2 does Y2." rows, each opening a fresh subject, is a list
   wearing paragraph clothes. Thread it (subordinate, connect, lead with
   the point the facts support) or make it a real list.
12. **American spelling.** Color, labeled, behavior, center, organize. British
   spellings in US-English prose read as generated.

13. **Literal over mannered.** When a literal phrase is available, use
   it. A figure of speech makes the reader translate it back, and a
   coined name ("the reminder trap") makes an observation sound like a
   finding. Say "a setting worth changing", not "a dial worth turning",
   and "still matters" where "earns its keep" was reaching for color.

## Numbers

Generated technical prose inlines figures far more often than authored prose
does. The discipline is selection, not deletion.

- A table is for values a reader compares across or down. In a report,
  spec or results doc, that usually means four to twenty values go in a
  table. More than twenty want a chart. A memo, letter or postmortem keeps
  its figures in prose. It spreads them across sentences and uses a table
  only for a real comparison. In Slack, a PR description or an
  email, the prose caps below are the whole rule.
- At most three figures in a sentence, and only when they form one
  comparison. Two unrelated measurements don't share a sentence. A prose
  paragraph gets twelve digits, dates included. Digits inside names such as
  A4, B12, p99 and IPv6 don't count. The caps are on running prose, so
  lists and tables are exempt. Spelled-out numerals count too: "a fifth of
  them" and "twice a week" load a reader the same way 0.2 and 2 do.
- **Never derive in prose.** State the result and stop. A sentence that walks
  the arithmetic ("2,016 free lunches a day: 36 schools, 280 pupils each, a
  fifth of them on the free plan") spends all of a reader's working memory
  before it reaches its point. Working memory holds about four chunks. If
  the derivation matters, give it a table, a figure, or a footnote the
  reader can choose. Readers stop tracking after the third figure in a
  paragraph, so put the one the claim rests on first.
- Rounding depends on the genre. A status note or a Slack post can round
  to two significant figures when the exact value survives somewhere else,
  such as a table, an appendix or a linked source. With nowhere to put
  the precise figure, keep it in the sentence. Rounding a number out of
  the document entirely loses data. A spec, a results doc or a postmortem
  keeps the measured value and puts no "about" on it. There an
  `over-precise-pct` finding on a measured value stays open.
- A derived number gets no more significant figures than its least precise
  input. "About 3,482" is a contradiction. Pick the hedge or the precision.
- Let the table hold the values while the prose names the takeaway. Don't
  walk the cells.
- Keep the exact number inline when the claim rests on it (the SLO, the
  limit that was hit, the headline result), when someone will act on or
  reproduce it (config, thresholds, versions, timestamps, money, the inputs
  behind an estimate), or when the margin is the point. The detector's
  `table-restated` finding fires on these every time because it has no
  exception for them built in. That's the tool being mechanical, and the
  rule still stands. Keep the figure inline per this rule and keep the
  `table-restated` finding open. Don't chase it to zero by deleting the one
  number a reader needs without opening the table.
- One headline number per claim of change, where a before/after pair counts
  as one. "median checkout went from 90 seconds to 35" is a single figure in
  this sense. Its delta belongs in the next sentence. Stripping specificity
  is the worse failure.
- A claim of change with no number at all is usually a defect, but not when
  you're revising and the source never had one. Leave it unquantified and
  say so, or ask. Never supply the figure yourself.

## Examples and identifiers in prose

Explanatory prose names things by what they do. Each quoted string, example
and figure is something the reader has to stop and decode.

- One example per point, or none when the term is plain. "Such as A, B or
  C" is a list the reader skims.
- Keep code strings, enum values, record ids and file names out of
  sentences. Say what the thing is. Keep an identifier only when the reader
  has to type or search for it, and then once.
- Every link shows a name. The address goes in the link target: "the
  [capture data contract](url)", never a path or URL as the visible text.
- In a doc that explains, keep only the figures a reader acts on. The rest
  belong in the source the doc links to.

## Register

Humanized means authored, not casual. A design doc stays technical, a Slack
post stays loose and keeps its exclamation point and its one emoji, a PR
description stays factual and short, an email stays direct. A launch post
that loses all its warmth is as badly revised as one full of "thrilled".
Don't bolt on folksy filler to sound human. Match the document's job first
and the voice profile second.

Tickets and status writeups (Jira, Linear, GitHub issues) get their own
shape. The story comes first, in plain prose: the symptom as a user or
data consumer sees it, then in plain terms how the system works, what
went wrong and what done looks like. The specifics the story would
otherwise trip over go in a list at the end under a plain heading like
"Details". That covers ticket keys, versions, config keys, hostnames,
counts, dates and links. Move facts there. Don't drop them: every one in
the original ends up in the story or the list. A ticket reference shows
only its id, with the URL in the link target: `[TIK-1234](url)`, never the
bare URL (`ticket-url`). The `fact-dense-paragraph`
finding usually means a paragraph needs this split (tells 23f).

## Pull requests

A PR description is for a reviewer deciding what to look at, and anyone on
the team should be able to follow it. It says where the change stands, not
how it got there. These rules override "never drop a fact" for PR
descriptions: cutting history and surplus figures is the point, so name
what you cut in the report line.

- **Current state only.** What the change does, why it's needed, how it
  was tested, and what a reviewer has to know. No bisect story, no review
  rounds, no "initially we tried". The commits hold the history.
- **Story first, details last.** Same shape as a ticket. Open with the
  symptom a user or operator sees. Then, in plain terms, say how the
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

Run the description through `check_tells.sh --pr <file>`, which adds a word
budget, history phrases, number density, results tables, untracked open
items and code-dense story paragraphs to the usual checks. A section
headed Details is left out of the budget, the density and the code count. For the rest of the PR:

- `scripts/diff_comments.py <base> > comments.md`, then
  `check_tells.sh comments.md`, checks the comments the branch adds.
- `check_tells.sh --changed <base>` checks the Markdown files it changes.

## Workflow

1. Fix the structure before any sentence-level work. Read the headings
   alone. If they'd fit any other document of this genre, the skeleton is
   generated no matter how the sentences read. Cut the throat-clearing
   intro and the recap outro, merge symmetric sections, and let the hard
   part take more room than the easy parts. Sentence polish on a section
   you should have cut is wasted.
2. Draft or revise from the underlying meaning, following the recipe.
2a. **Check what the reader sees, in the form the reader sees it.** The
   script reads an HTML page directly: h1 to h6 become headings, and p,
   li, td and figcaption become paragraphs, with bold kept and scripts,
   styles and SVG dropped. Line numbers then refer to that extracted text.
   For a PDF source, slide or other markup, convert it to Markdown first
   (headings as `#`, bold as `**`, lists as `-`, the subtitle as its own
   line). Stripping the tags blinds the structure
   rules: the bold-label list and the tagline under the title read as
   ordinary sentences. Include every visible string: title, subtitle or
   byline, headings, captions, chart and table labels, table cells, the
   glossary. A title and a subtitle are the first thing read, so they get
   the most scrutiny, not the least.
2b. **Read it once as a skeptical editor before the script.** Read the
   title, the subtitle and the headings alone, then the first paragraph.
   Ask of each: could this sit on any other document, does it sell, does it
   join two claims with "and", does it open with a result the reader has no
   context for? Then look for lists of bold lead-ins, three short labels in
   a row, balanced "some places, others" filler, and any sentence about the
   world that the source doesn't back. Fix those by hand. The script runs
   after, to catch what you missed.
3. Save the prose to a file (a scratch file if it's headed for chat or
   Slack) and run the script on it directly. It's an executable shell
   script, so don't prefix it with `python3`:
   `~/.claude/skills/humanize-writing/scripts/check_tells.sh --json <file>`
4. If it reports findings, fix in this order, for up to 3 passes total,
   re-running the script after each pass. Each finding has a `tier`. A
   `p0` finding is fixed on sight, alone or not: a contrast frame, a
   slogan or closing kicker, a staged run-up ("Here's the catch:", "The
   result?") or a correction aimed at nobody. A `weak` finding (a dash,
   a curly quote, a stacked hedge) is a habit careful writers share, so
   it counts only inside a cluster and `counted` says whether it does.
   An `advisory` finding (`authorless`, `no-hedges`) is a prompt to look,
   never a defect on its own, and it doesn't count toward the score.
   0. **P0 findings first**, wherever they are.
   1. **Clusters next.** `metrics.clusters` names paragraphs with 3 or
      more findings. Those are the real signal (see Guardrails). Rewrite
      the whole paragraph from its point instead of word by word. The
      `line` a cluster reports is only the paragraph's first line. A
      "paragraph" is a run of non-blank source lines, so it can be many
      lines long when the source has no blank lines between short
      sentences. Read the whole run.
   2. **Remaining findings by severity**, highest first. Each finding's
      `scope` says what the fix has to touch.
      - `sentence`: rewrite the sentence the span is in.
      - `paragraph`: restructure the paragraph or list by varying the
        rhythm, dropping the bold labels or, in a genre that takes a
        table, moving figures to one (see the Numbers section). A
        sentence rewrite won't clear it.
      - `document`: a count or rate across the file. No single edit
        clears it, so fix what you can in passing and name it in the
        report.

      For sentence findings, rewrite the whole sentence. A swapped synonym
      keeps the generated cadence, which is what the finding is actually
      about. Pick the kind of fix from the finding's `layer`
      instead of the specific word it named:
      - `lexical`: name the concrete thing the word was standing in for.
        Don't fill the gap with padding ("in a number of ways", "should
        hopefully"). Padding is a new finding in its own right (tells 28f).
      - `structural`: state the claim directly. Cut the scaffold, the
        transition tic, or the manufactured contrast around it.
      - `grammatical`: end the sentence at the fact. If there's a
        consequence, say it in its own sentence. Where the relation
        matters, one of item 10's joins ("but", "because", "until") can
        carry it in one sentence.
      - `discourse`: commit to the claim or cut the sentence. If it's
        vague because the source is vague, say so or ask. Never invent
        a specific to fill the gap.
   3. Stop after 3 passes or once nothing but scattered severity-1
      findings remain, whichever comes first. Hitting the pass cap with
      real findings still open, severity 2 or 3 included, is a normal and
      sufficient reason to stop. It doesn't mean you did it wrong. A
      nonzero score is fine. The goal is prose a skilled reader doesn't
      wince at, not a 0.
   Findings kept on purpose are fine. Name them in the report line instead
   of arguing with the script. They include literal uses, quoted material
   and the user's own voice per the voice profile. Per the Numbers section
   above, a sanctioned `table-restated` is one too. An `over-precise-pct` finding stays
   on a measured value in a spec, results doc or postmortem.
5. Check what the revision added: run
   `~/.claude/skills/humanize-writing/scripts/check_tells.sh --diff <original> <revised>`
   against the pre-edit and post-edit versions. It reports only what your
   edits changed. That means findings they introduced (padding in place of
   a banned word, a sentence split that created a new ", and" clause), any
   number, date, URL or quoted string from the original that's now gone,
   and growth over 15%. Fix every added finding and every dropped fact
   before you report done. Put a dropped fact back. If it was invented in
   the first place and never came from the source, the invention is the
   bug and the check is right.
   `fact_lock.py` still runs the fact half on its own.
6. Log what you accepted, only if the environment has
   `DESLOP_LOG_TRIPLES=1`. Check with `echo $DESLOP_LOG_TRIPLES` and skip
   this step otherwise. For each rewrite you kept (leaving out ones you
   reverted or the user rejected), run:
   `~/.claude/skills/humanize-writing/scripts/log_triple.py --rule <id> --layer <layer> --original "<span>" --rewrite "<new text>" --score-before <N> --score-after <N>`
   using the finding's `rule` and `layer` from the JSON and the
   document's `metrics.score` before and after your edits. On a dense
   document, log one representative triple per distinct rule id instead
   of one per instance. The log goes to `logs/triples.jsonl` in the
   skill's repo (gitignored). It's local training data for a rewrite
   judge.
7. **Fresh-reader pass**, required for pages, proposals, design docs and
   anything over about 300 words. See the section below.
8. Walk the self-audit checklist.
9. Report what changed in one or two lines. Show the document and skip
   the lecture about it.

## Fresh-reader pass

The script and your own read both know what the draft meant to say. A
reader who doesn't will catch what neither of you can, so hand the text to
one.

1. Save the text exactly as a reader sees it: the rendered page, the
   Markdown, or the message. Leave out the source notes, the conversation
   and the findings.
2. Give only that file to a subagent with a fresh context and this
   prompt: "Mark every line you'd bet a model wrote, and say why." Add
   nothing else, so the reader isn't primed with the rules or with your
   intent.
3. Read the text aloud yourself, start to finish, and mark each place you
   stumble, run out of breath, or hear a slogan.
4. Fix the lines both of you marked first, then the rest that hold up.
   A mark is a reason to look again. Rewrite only where the line
   reads worse than it should, and take every replacement from the source.
5. Run the script again on the result, with `--diff` against the version
   before this pass.

## Self-audit checklist

Walk each item. Don't paste the list into your response unless the user
asks for it. The report stays one or two lines.

- [ ] PR descriptions and tickets: symptom first, then a plain-terms story; identifiers and figures in Details at the end
- [ ] PR descriptions: current state only, story under about 250 words, readable by a newcomer, one or two figures, every open item fixed, dropped or ticketed
- [ ] Table cells got the same pass as the prose, with their facts kept
- [ ] Sentence lengths vary with no run of same-shape sentences. Consecutive sentences don't all open with fresh bare subjects
- [ ] Bullets only where content has parts, with lumpy items instead of symmetric ones
- [ ] The document commits to something. No balanced both-sidesing
- [ ] No padded intro or recap outro
- [ ] No template sections ("Challenges and Future Outlook" and kin)
- [ ] Each thing keeps one name throughout
- [ ] No more than two "X, Y, and Z" triples in the document
- [ ] Attribution is specific or absent
- [ ] No significance inflation
- [ ] Headers are specific, or there's no header. No heading holds a semicolon or a contrast, no stock head ("Why it matters", "Bottom line", "TL;DR"), and the headings don't all share one shape
- [ ] No slogans: no verbless fragment triples, "Less X, more Y", "Not X. Y.", "the more ..., the more ...", tie-back closers or closing kickers. A colon introduces a list or an example, never a reveal
- [ ] No appositive labels. Every heading, figure title and caption names its subject with words that could be spoken aloud, never two noun phrases joined by a comma ("One timetable, three campuses")
- [ ] Nothing is defined by what it isn't ("it's X, not Y", "isn't X, it's Y", negated headings), and there's no manufactured foil in the affirmative forms either ("X rather than Y", "as opposed to Y"). A foil stays only when Y was a real option, a rejected decision, or a live misconception. When the source's own claim is a contrast, keep it once and state it plainly
- [ ] No correction residue: after a revision, nothing denies a claim that only an earlier draft or the conversation made ("X doesn't use Y" left over from a draft that said it did). State the current fact
- [ ] No sentence paraphrases itself, and no stubby echo sentence ("That takes preferences.") restates the claim before it
- [ ] No sentence chains three or more clauses, and joins don't land on every sentence. A short ", and" or ", but" where the second clause turns on the first is fine, and so is "because" where the reason matters. A second fact hitched on with an appositive, ", which", ", with" or a participle gets its own sentence. Some sentences run long
- [ ] At most one semicolon in the document
- [ ] One example per point at most. No code strings or ids a reader doesn't need to type. Every link shows a name, never a path or URL
- [ ] Figures obey the number rules: three per sentence, a dozen digits per paragraph, rounded only where the genre allows it, not restated from a table
- [ ] First person states judgments. It doesn't log the steps you took. Not every fact comes with its reason, every anomaly with its explanation, or every story with its lesson. Loose ends and admissions come from the source, never added for texture
- [ ] Paragraphs end on their last fact or on what was decided. No crafted similes in technical prose. Numbers that don't reconcile in the source stay unreconciled. A template section with nothing to say is marked TBD or cut
- [ ] Every claim of change has exactly one number. The figures a claim rests on are still exact
- [ ] No trailing participial clause (", ensuring X", ", highlighting Y")
- [ ] Sections are lumpy. The hard part got the most room
- [ ] Something is left open, if the source has one. Never manufacture an open question
- [ ] Nothing claims more certainty than the source has. Real uncertainty is hedged, but don't manufacture doubt
- [ ] No overcorrection: no staccato stack, no fake-candid opener, no synonym swaps

## Guardrails

- Never bring the banned-word or banned-phrase list into your own
  rewriting reasoning as a thing to avoid in general. Work from the
  specific findings this run of the script produced. Priming a rewrite
  with a list of words not to use has limited effect and can backfire.
  Fix what's actually on the page instead of generating defensively.
- Clusters count, single instances don't, P0 findings aside. One stiff
  verb isn't proof of anything, so don't gut legitimate prose. Look for
  three or four tells converging before you rewrite a passage. Detectors
  flag careful human prose all the time for the same reason.
- Detection alone never authorizes a rewrite. A finding says where to
  look. Rewrite only when the sentence reads worse than a plain version
  would.
- Every edit's information comes from the source. A rewrite may cut,
  reorder and rephrase. It never adds a fact, a feeling or an experience
  the source doesn't have.
- Never inject these while revising: an invented experience ("When I
  first ran it..."), manufactured stakes ("now more than ever"),
  performed candor ("Let's be honest"), or dramatic fragments ("Then it
  broke."). Each is a tell the rewrite created.
- Quoted examples of bad writing are exempt. A document about writing
  quotes the tells it discusses, so leave those quotes alone. The script
  skips findings inside double quotes for the same reason.
- Don't flag a passive just for being passive. It's the right choice when
  the actor is unknown or beside the point, or when it keeps the topic in
  subject position. The script has no passive rule on purpose.
- The overcorrection catalog is in `reference/tells.md` under
  Overcorrection. Read it if a revision pass is running long. Word salad,
  broetry and performed candor are worse than the tells they replaced.
- Revising someone else's text: check for a non-AI explanation before
  rewriting.
- Count the changes the script didn't flag and the checklist doesn't name.
  More than about 8 of those per 500 words means you're overcorrecting, so
  back off. Fixing every mechanical finding in a dense document isn't
  overcorrection even when it touches every sentence.
- Don't compress prose into clipped slogans. Staccato is the
  overcorrected tell, and the script flags it as `staccato-run`. A clean
  run that got there by splitting sentences isn't clean.
- When unsplicing semicolon or colon chains, re-link the clauses (and,
  but, because, until) or reshape the paragraph. A row of disconnected
  declaratives is the same tell with different punctuation.
- Replacements come from the source or from asking, never from invention.
  That includes the replacement for a sentence you cut for being
  unsupported. Don't swap one unverified claim for another.
- The checker is a floor, not the verdict. Never report a document as
  clean or "plain otherwise" while findings are still open and unread, and
  never skip the fresh-reader pass because the script went quiet. The
  script misses slogans, taglines and pitch-style lists that a person
  spots in a second.
- Break any of these rules sooner than write something barbarous.

## Improving this skill

This skill is meant to grow. When the user corrects the same thing twice,
that's a rule. Route it:

- **Mechanically scannable** (a word, phrase, punctuation mark, or
  formatting pattern a regex can catch): add it to
  `scripts/check_tells.sh`, not to this file.
- **Judgment call** (structure, tone, rhythm): add a short entry with a
  before/after pair to `reference/tells.md`, or a line to the checklist
  here if it's universal.

Don't leave a rule you keep overriding. Fix it or delete it. After changing
this file, the script, or the catalog, run the eval in
`evals/EXPECTATIONS.md`. Tell the user in one line what changed. Ask before
loosening or removing a rule, though small additive tweaks don't need
permission.

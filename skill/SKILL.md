---
name: humanize-writing
description: Use when writing or revising any prose document (docs, READMEs, reports, emails, Slack posts, PR descriptions), or when asked to humanize, deslop or de-AI text or fix its tone.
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
  direction of change survives, except in a page that explains or answers
  questions (docs, an FAQ, a guide). There, a detail the reader won't act
  on goes, even when it's true, as Simplify below says. Name what you cut
  in the report line.
  Table cells are prose too, so revise them with the rest.
  The stance rule below still applies, but a stance you add has to come from
  a commitment the document already makes. If it endorses an approach,
  say so in the author's own person. Don't attribute an opinion the text
  doesn't hold. When the document needs a position it never takes, ask the
  author for one.

Paths below start at `<skill>`, this skill's base directory. Claude Code
shows it when the skill loads. Write the full path in every command.

When writing as the user, read the voice profile and match it. It's
`~/.claude/deslop/voice.md` (or `$DESLOP_HOME/voice.md`). An older
install may keep it at `<skill>/voice.local.md`. With neither, read
`<skill>/voice.md`. If it's still the unfilled template,
use the recipe alone and offer to calibrate once. When revising,
consult `<skill>/reference/tells.md` for the full catalog with examples. It's long,
so read only the section you need: Content, Language, or Structure and
formatting. For PR
descriptions, also read `<skill>/reference/pull-requests.md`. For
checking only the prose a branch changed, allowing a repo's jargon
(`.deslop.json`) or setting up a hook, see `<skill>/reference/other-projects.md`.

## Voice recipe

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
   ticket or PR opens with the symptom, as `<skill>/reference/pull-requests.md`
   says. A postmortem runs in time order. A design doc can build from
   the problem to the choice. Don't put a summary paragraph on top of
   every document by habit.
10. **Join clauses with a subordinating word.** Don't hitch a second
   fact on with a comma: ", which ...", ", with the ...", ", while ...",
   ", so ...", ", and ..." or a participle like ", checked against". If a
   sentence has two commas that aren't separating list items, split the
   chain. Two clauses can share a sentence when a subordinating word says
   how they relate: because, although, until, once, when. A comma with
   "and", "but" or "so" doesn't count. Use the join where the relation
   matters to the reader. A reason on every fact is its own tell, as
   tells.md 27m says. So is a paragraph of short one-fact sentences.
   Don't split everything.
   - Before: "Late books go to the returns cart, which is emptied by the morning shift, sorted by branch."
   - After: "Late books wait on the returns cart until the morning shift empties it. They're sorted by branch."
11. **Thread sentences with the known-new contract.** Open a sentence from
   something the previous one established, then add the new thing. A run of
   "X1 does Y1. X2 does Y2." rows, each opening a fresh subject, is a list
   wearing paragraph clothes. Thread it (subordinate, connect, lead with
   the point the facts support) or make it a real list.
12. **American spelling.** Color, labeled, behavior, center, organize. British
   spellings in US-English prose read as generated.

## Numbers

Generated prose inlines far more figures than authored prose does. When
the text has numbers, read `<skill>/reference/numbers.md` and follow it: which
figures go in a table, how many fit in a sentence, and when to round.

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

## Simplify

Generated writing piles on true details, and a reader drowns in them. The
answer they came for gets lost. Each sentence should carry something the
reader needs for the question at hand. Provenance, build channels,
per-machine settings and how a tool was run all belong on the page that
links out, not in the answer. When a sentence offers a link to the
specifics, it names one or two of them, not every one.
- Before: "x265 4.3 at medium, as Homebrew ships it on the Mac. The cloud machines built it from the release tarball. [How x265 was run](x265-run.md) has the exact build, the command for each goal, the thread settings and the instruction sets on each machine."
- After: "x265 4.3 at medium. [How x265 was run](x265-run.md) has the exact build and the command for each goal."

Watch concept load too. A sentence that makes the reader hold several of
the page's own terms at once ("capped VBR", "headline cells", "target
bitrate") and a distinction between them is hard to read even when it's
short, and no pattern catches it. Reread each paragraph as a newcomer
who knows the field but not this page. Flag any sentence you'd have to
read twice, or that explains a distinction the reader didn't ask about.
Then say the basic fact and stop.
- Before: "Capped VBR has its own tables because its files share a target bitrate where the headline cells share a size."
- After: "Capped VBR has its own tables."

Don't add detail while revising. If a draft grows, it should be because a
missing answer was put in, not because you made the text more complete.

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

## Workflow

1. Fix the structure before any sentence-level work. Read the headings
   alone. If they'd fit any other document of this genre, the skeleton is
   generated no matter how the sentences read. Cut the throat-clearing
   intro and the recap outro, merge symmetric sections, and let the hard
   part take more room than the easy parts. Sentence polish on a section
   you should have cut is wasted.
2. Draft or revise from the underlying meaning, following the recipe. Before
   checking it, make one semantic sweep that the script cannot do. Make the
   thing that carries metadata the subject of its sentence: a caption names
   things, a link opens or points somewhere, a table shows values. Do not
   leave the relationship as furniture around a sentence ("under X", "beside
   Y"). Repeat the needed noun when `it`, `its`, `this`, or `them` could name
   more than one thing. A sentence fails this sweep when a reader can draw two
   plausible diagrams of what modifies, links to, or produced what. This is a
   readability check, not a new list of forbidden constructions.
2a. **Check what the reader sees, in the form the reader sees it.** For
   an HTML page, PDF source, slide or any document with markup, convert it
   to Markdown first (headings as `#`, bold as `**`, lists as `-`, the
   subtitle as its own line). Stripping the tags blinds the structure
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
   `<skill>/scripts/check_tells.sh --json <file>`
4. If it reports findings, fix in this order, for up to 3 passes total,
   re-running the script after each pass:
   1. **Clusters first.** `metrics.clusters` names paragraphs with 3 or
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
        table, moving figures to one (see `<skill>/reference/numbers.md`). A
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
        matters, item 10's subordinating word ("because", "until") can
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
   and the user's own voice per the voice profile. Per `<skill>/reference/numbers.md`, a sanctioned `table-restated` is one too. An `over-precise-pct` finding stays
   on a measured value in a spec, results doc or postmortem.
5. Check what the revision added: run
   `<skill>/scripts/check_tells.sh --diff <original> <revised>`
   against the pre-edit and post-edit versions. It reports only what your
   edits changed. That means findings they introduced (padding in place of
   a banned word, a sentence split that created a new ", and" clause), any
   number, date, URL or quoted string from the original that's now gone,
   and growth over 15%. Fix every added finding and every dropped fact
   before you report done. Put a dropped fact back. If it was invented in
   the first place and never came from the source, the invention is the
   bug and the check is right.
   `<skill>/scripts/fact_lock.py` still runs the fact half on its own.
6. If `DESLOP_LOG_TRIPLES=1` is set, log the rewrites you kept, as
   `<skill>/reference/maintaining.md` describes. Skip this step otherwise.
7. Walk the self-audit checklist in `<skill>/reference/checklist.md`.
8. Report what changed in one or two lines. Show the document and skip
   the lecture about it.

## Guardrails

- Never bring the banned-word or banned-phrase list into your own
  rewriting reasoning as a thing to avoid in general. Work from the
  specific findings this run of the script produced. Priming a rewrite
  with a list of words not to use has limited effect and can backfire.
  Fix what's actually on the page instead of generating defensively.
- Clusters count, single instances don't. One stiff verb isn't proof of
  anything, so don't gut legitimate prose. Look for three or four tells
  converging before you rewrite a passage. Detectors flag careful human
  prose all the time for the same reason.
- The overcorrection catalog is in `<skill>/reference/tells.md` under
  Overcorrection. Read it if a revision pass is running long. Word salad,
  broetry and performed candor are worse than the tells they replaced.
- Revising someone else's text: check for a non-AI explanation before
  rewriting.
- Count the changes the script didn't flag and the checklist doesn't name.
  More than about 8 of those per 500 words means you're overcorrecting, so
  back off. Fixing every mechanical finding in a dense document isn't
  overcorrection even when it touches every sentence.
- Don't compress prose into clipped slogans. Staccato is the
  overcorrected tell.
- When unsplicing semicolon or colon chains, re-link the clauses (because,
  so, which) or reshape the paragraph. A row of disconnected declaratives
  is the same tell with different punctuation.
- Replacements come from the source or from asking, never from invention.
  That includes the replacement for a sentence you cut for being
  unsupported. Don't swap one unverified claim for another.
- The checker is a floor, not the verdict. Never report a document as
  clean or "plain otherwise" while findings are still open and unread, and
  never skip the read-through in workflow step 2b because the script went quiet. It
  misses slogans, taglines and pitch-style lists that a person spots in a
  second.
- Break any of these rules sooner than write something barbarous.

## Changing this skill

To add a rule or change the recipe, read `<skill>/reference/maintaining.md`.
Make the change in a checkout of
[terranvigil/deslop](https://github.com/terranvigil/deslop), never in an
installed copy: a plugin update overwrites the installed files.

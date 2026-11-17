# Catalog of AI tells

Read this when revising a document or when a script finding needs context.
Each entry names the tell, then gives a before/after pair. Mechanical tells
such as banned words, phrases, punctuation and formatting live in
`scripts/check_tells.sh`. The before-examples below may still contain them
as demonstration text.

Every entry has one of four layer tags in brackets. `[lexical]` covers word
and phrase choice, and `[structural]` covers rhetorical form, formatting and
document layout. `[grammatical]` covers clause construction such as
participial clauses, nominalizations and coordination. `[discourse]` covers
vagueness, redundancy, missing commitment and register. The tag names the
primary layer. Some entries touch two.

## Content

1. **Significance inflation.** [discourse] Puffing arbitrary facts up as historic.
   - Before: "The new booking calendar marks a pivotal moment for the clinic's front desk."
   - After: "The new booking calendar replaces the paper appointment book at the front desk."
2. **Trailing "-ing" significance clause.** [grammatical] A participial clause bolted onto a fact to assert meaning.
   - Before: "Recipe pages now load photos last, making it easier for readers on slow connections."
   - After: "Recipe pages now load photos last, so on a slow connection the ingredient list shows up first."
3. **Promotional tone.** [lexical] Travel-guide adjectives on technical subjects.
   - Before: "Crumbline offers a rich set of powerful ordering features."
   - After: "Crumbline takes cake orders by pickup time, size, and allergy note."
4. **Vague attribution.** [discourse] Sourcing a claim to nobody.
   - Before: "Industry reports suggest bike docks fail most often in the first hard frost."
   - After: name the actual source, or drop the claim.
5. **"Challenges and Future Outlook" formula.** [structural] Praise, then "despite these challenges", then vague optimism. Delete the frame and state the open problems plainly.
6. **Canned notability.** [discourse] Listing where something was "featured" or "profiled" instead of saying what it does.

## Language

7. **Copula avoidance.** [lexical] "serves as / stands as / functions as / represents / boasts / features / offers" where is/has works.
   - Before: "At the Saturday market, one tablet on the counter functions as both till and order board."
   - After: "At the Saturday market, the counter tablet is the till and the order board."
7b. **Work that "lands".** [lexical] A change, a migration, a PR, or a fix that "lands"
or "landed". Reserve the verb for things that physically land, like an
aircraft or a probe. When work arrives, say shipped, went out, is live, is
in place. This holds in Slack too, where "the migration landed" feels
natural. Slack is the register the tell hides in, so it gets no exception.
   - Before: "Crumbline's allergen filter landed on Tuesday after two rounds of review."
   - After: "Crumbline's allergen filter went live on Tuesday after two rounds of review."

7a. **Possessive "carry".** [lexical] A system, field, doc, or config "carries" an attribute where has/holds/stores/records is the plain verb. "Pantry carries the allergenCodes field", "the export carries the full menu", "each order carries empty notes". Literal transport ("the van does not carry chilled goods", "the page number is carried in the query string") is fine.
   - Before: "Every hold record carries a pickup-by date, and the branch desk prints it on the slip."
   - After: "Every hold record has a pickup-by date, which the branch desk prints on the slip."
8. **Negative parallelism.** [structural] "Not just X, but Y", "not X, but Y", reflexive "X rather than Y".
   - Before: "This release is not only fixing the double bookings but also giving each dentist a calendar of their own."
   - After: "Each dentist now gets a calendar of their own, which ends the double bookings."
8a. **Appositive label.** [structural] Two noun phrases joined by a comma, with no verb between them, used as a title, heading, figure caption or section label: "One depot, six routes", "A real refund, one step at a time", "Two kitchens, one menu, one printer", "Checklists, not hunches". The tail form ("..., both shipping now", "..., each with its own X", "..., all at Y") is the same move. A verb earlier in the sentence doesn't redeem a tacked-on appositive.
   - Before: "One depot, six routes"
   - After: "Delivery routes from the north depot"
   - **Why it happens, so you can catch it in yourself.** The appositive dodges the verb. Naming a thing plainly is a falsifiable claim about what it *is*. A comma-joined pair implies a relationship without ever stating one, so it sounds like a claim and costs nothing. Two other pressures push the same way. Editorial headlines and talk titles use the form constantly, and they're dense in the training data and read as "designed". Once a comma follows a short noun phrase, the likeliest continuation is another noun phrase built the same way, even more so with a number in it. That's why the count form ("Three X, one Y") is the most common variant.
   - The fix is almost always to name the subject and stop. If the second half holds real information, give it a verb and make it a sentence. check_tells scans the count-led and trailing forms, plus headings that join two phrases with a comma. The verbless caption still needs a human eye.

8b. **Contrast scaffold, negated form.** [structural] "Isn't X, it's Y", "X; it doesn't Y", or a trailing ", not Y" tacked onto a claim that was already complete. The negated half says what something isn't before naming what it is. That drags the reader through a claim nobody needed to make.
   - Before: "For most parents the closure text isn't a courtesy, it's the only notice they get."
   - After: "For most parents the closure text is the only notice they get."
   - Cut the negated half and let the positive claim stand alone. If the negated half names a real misconception the reader is likely holding, keep it once, stated plainly, without the "it's Y" scaffold around it. check_tells scans the three written forms (`scaffold-isnt`, `scaffold-semicolon`, `trailing-not`). A negated heading needs a human eye.

8c. **Manufactured foil.** [structural] The claim arrives strapped to an alternative nobody raised: "X rather than Y", "as opposed to Y", "not so much X as Y", "it reads as X instead of Y". 8b covers the negated forms of the same move. This affirmative form slips past a reader who's watching for "not X, but Y". Generated prose reaches for a foil because a contrast gives a sentence its form for free. The foil is usually a straw one the writer invented on the spot.
   - Before: "Members of the farm co-op pick up a weekly box, as opposed to ordering item by item."
   - After: "Members of the farm co-op pick up a weekly box."
   - The test is whether Y was ever on the table. A foil earns its place when it names a real option someone weighed ("we emailed the reminders instead of buying an SMS plan"), a decision the document already rejected, or a misconception the reader is likely holding. Otherwise cut it and let the positive claim stand. Cutting is usually the whole fix, since the sentence rarely needs rewriting around the hole.

8e. **Second fact hitched on by a comma.** [grammatical] A sentence states one thing, then
   hitches a second fact on with a comma. The second fact can be an
   appositive ("...printed on the hold slip, the same slip the desk hands
   out"), a "which means" clause or a "much like" comparison. Each is a fact
   of its own and wants its own sentence. Chained, they read generated even
   when every clause is true.
   - Before: "Couriers open a locker by scanning its code with their phone, which means a flat battery stops the whole drop."
   - After: "Because couriers open each locker by scanning its code with their phone, a flat battery stops the whole drop."
   - Keep the long/short variation the recipe asks for. When a sentence holds two facts, split that sentence and leave the others alone.
   - The same habit shows up as ", which has/is/includes", ", with the X and Y", ", while ..." and a past participle such as ", checked against". Each tacks a second fact onto the first. The detector catches the common forms as hitched-which, hitched-with, hitched-while and hitched-participle.
   - Before: "The three numbers the ticket asks for, checked against current code and data on 22 October, with the poster text and figure for Godeffroy."
   - After: "The three numbers the ticket asks for were checked against current code and data on 22 October. The poster text and figure for Godeffroy follow them."
   - A test for your own drafts: if a sentence has three or more clauses, it's carrying more than one fact. Split the one that doesn't depend on the others.
8h. **A join on every sentence.** [grammatical] A comma plus "and", "but"
or "so", or a bare "and" between two clauses, is ordinary English when
both clauses are short and the second turns on the first. The tell is
the density, with most sentences in a paragraph built as "X, and Y", or one
sentence chaining three clauses. The detector fires `comma-and-clause`
and `hitched-while` only when a paragraph has two or more joins and more
than one per three sentences. Fix the paragraph as a whole. Keep the
one where the relation matters, name it with "because" or "until" if
that's the relation, and let the other facts stand alone. ", so" is the
loosest of the three, since it hitches a consequence on without saying
why.
   - Before: "Returns go through the front desk, and the drop box is emptied only on Mondays. Late fees are waived in August, but the branch still sends reminders, and most people renew online anyway."
   - After: "Returns go through the front desk, and the drop box is emptied only on Mondays. Late fees are waived in August. The branch still sends reminders, though most people renew online anyway."
   - Before: "Each allotment plot has its own water meter and we read them on the last Sunday of the month."
   - After: "We read each allotment plot's water meter on the last Sunday of the month."
   - Before: "A hard-compressed frame has lost detail, so a rising average warns that quality is slipping."
   - After: "Because a hard-compressed frame has lost detail, a rising average means quality is slipping."
   - An imperative hitched on with ", and" is the same habit: a thank-you or statement, then a request in the same sentence (comma-and-imperative).
   - Before: "Shout-out to the whole crew, and ping me with any questions!"
   - After: "Shout-out to the whole crew! Ping me with any questions."

8g. **Sing-song verb triple.** [structural] Three parallel verb phrases in one sentence,
   often with a rhythm to them: "weigh the next parcels, price the route,
   and reload before the van leaves". The reader hears the cadence before
   the content.
   - Before: "The forecast lets the bakery size each morning's bake, add staff ahead of a holiday rush, and hold back flour for the orders the weekend will depend on."
   - After: "The forecast says what's coming: how many loaves each day needs, which mornings will be busy, and which orders the weekend depends on. So the bakery can plan the bake, add a baker before a holiday, and keep flour back where it counts."
   - The fix is to say what the thing knows and what it does with it as plain statements. A list of three is fine when the list itself is the content, like three modes or three files. It's the tell when it's three verbs performing thoroughness.

8f. **Contrast as a habit.** [structural] Rules 8 and 8c cover single instances. This is
   the page-wide version. A document where ", not X", "rather than", "instead
   of" recur every few paragraphs reads generated however well each instance
   is justified. check_tells fires a summary above 1 per 400 words. The fix
   is the same as 8c. State the fact and keep the one or two foils where the
   other option was real.

8d. **Self-restatement.** [discourse] One sentence makes a claim and then paraphrases itself, joined by a dash, colon or comma. It reads like emphasis and works like padding, because the second half adds no fact the first half lacked.
   - Before: "The sign-up form asks for two fields, so a parent has almost nothing to type."
   - After: "The sign-up form asks for two fields."
   - Marked forms ("in other words", "put another way", "which is to say") are scanned by check_tells. The unmarked form is the common one and needs a human eye. Read the second clause and ask what fact it adds. If the answer is none, keep whichever half is more concrete and delete the other. This is 8b's aphoristic echo compressed into a single sentence.

8i. **Heading as a slogan.** [structural] A heading built as a contrast or
an antithesis: "Bread is cheap; delivery isn't", "Mornings sell loaves;
evenings sell cake", "Flour got cheap and butter didn't".
A heading names what the section covers. If the contrast is the point,
the section's first sentence can make it. Stock heads do the same work
without a contrast: "Why it matters", "What this means for members", "At
a glance", "Bottom line", "In short", "TL;DR", "Why now". So does a set of
headings that all open the same way. The checker flags all three
(`heading-contrast`, `template-heading`, `heading-template`).
   - Before: "## Bread is cheap; delivery isn't"
   - After: "## What delivery costs the bakery"

8j. **Slogans.** [structural] Lines written to be quoted instead of read:
a triple of verbless fragments ("Shorter queues. Fresh bread. No
waiting."), "Less X, more Y", "Not X. Y.", "The more we bake, the more we
sell", "The X? A Y.", "That changes everything", and a tie-back closer
that starts "In short," and restates the paragraph. The fix is the
sentence the slogan was standing in for, with a subject, a verb and the
fact. The checker flags each shape.
   - Before: "Shorter queues. Fresh bread. No waiting."
   - After: "Bread now comes out at seven, so the queue is gone by half past."

8k. **Colon reveal.** [structural] A colon introduces a list or an
example. A colon that joins two clauses to stage a reveal ("Here's the
catch: nobody reads it", "The fix is simple: we cache it") is a drum roll.
Say the second clause as the sentence.

8l. **Arguing with no one.** [structural] A correction aimed at a claim
nobody made: "This does not prove that members prefer delivery", "should not be
confused with a benchmark". It's 33's correction residue written fresh.
Keep it only when a reader is likely to hold the wrong belief. The
checker flags the common forms as `corrective-frame`.

14c. **Self-posed question with an instant answer.** [structural] "The upshot? Fewer refunds."
    Manufactured drama, mid-paragraph. State the answer as a sentence.
    - Before: "We moved the appointment reminder to the evening before. The catch? Half the patients mute their phones after nine."
    - After: "We moved the appointment reminder to the evening before, though half the patients mute their phones after nine."
14d. **False-suspense transition.** [structural] "Here's the thing", "Here's where it gets
    interesting", "But here's why that matters". Promises a revelation and
    delivers the next ordinary fact.
    - Before: "And here's where it gets interesting: nobody had ever renewed a permit online."
    - After: "Nobody had ever renewed a permit online."
14e. **Pedagogical hand-holding.** [structural] "Let's break this down", "Think of it as a
    very patient school secretary", "Now that we've covered X, let's turn to Y".
    Announcing an explanation instead of giving one.
    - Before: "Let's walk through how the timetable solver works. Think of it as a very patient school secretary."
    - After: "The timetable solver places the hardest lessons first, labs and double periods, then fills the free slots around them."
14f. **Scene-setting opener and the invented persona.** [structural] "In an era of", "Imagine
    a world where", "Meet Dev, a courier who spends his mornings hunting for
    free lockers". Stock people and stock eras standing in for the real case.
    - Before: "Meet Dev, a courier who spends his mornings hunting for free lockers."
    - After: "In September, couriers on the east route spent 25 minutes a morning finding free lockers."
14g. **Unquantified intensifier.** [discourse] "significantly improves", "dramatically
    reduces" with no number anywhere near it. Either give the number or drop
    the adverb. The adverb without evidence is the tell.
    - Before: "Keeping the pantry list in memory dramatically reduced page load times."
    - After: "Keeping the pantry list in memory brought the recipe page from 2.1s to 0.4s."
14h. **Fake-candid opener.** [structural] "Honestly?", "Let's be real", "To be honest with
    you". Performed candor. Humanizing prompts generate these, so they now
    read as generated.

23c. **Derivation in prose.** [discourse] Showing the arithmetic that produced a figure: "About 99 kilos of flour a morning: 600 loaves, 150 grams each, plus a tenth for trim and waste." Every step is correct and the reader has stopped reading. Working memory holds about four chunks, according to [Cowan 2001](https://philpapers.org/rec/COWTMN). A derivation spends all four before the sentence reaches its point.
   - Before: as above.
   - After: "The morning bake uses about 99 kilos of flour."
   - The result is the claim. The derivation belongs in a footnote, a table, or a figure the reader can choose to look at. Spelled-out numerals cost the same as digits, so "a tenth" counts against the sentence cap the same way 0.1 would. Where the derivation really is the point, give it its own display block outside the sentence.

## Structure and formatting

15. **Bold-label bullets.** [structural] "**Speed:** it's fast." Make it prose or a real heading. In reference and definition docs, a key naming a stable field (Scope, Purpose, Dependencies, Speed) is legitimate structure and stays. An editorial verb dressed as a key ("**Refactored:**", "**Enhanced:**", "**Optimized:**") is the tell, because it's a sentence wearing a label. The script flags both. Keep the reference keys and say so in the report.
16. **Bold in running prose.** [structural] "refunds this term come to **$3,150**". Let the sentence carry it. Bold is for headings and table totals.
17. **Inline-header lists.** [structural] Every bullet shaped "Header: explanation". Lumpy prose beats symmetric bullets.
18. **Heading case drift.** [structural] Pick one heading convention and keep it everywhere. If the first heading is in sentence case, the rest should be too. Mixed casing across a doc is the tell.
19. **Cliche headers.** [structural] "Overview", "Key takeaways", "What changed", "Next steps". Specific title or no header.
19a. **"How we X" headers.** [structural] "How we get there", "How we prove it", "How it works", "Getting started", "The road to GA". Cutesy narration standing in for a real section name. Name the content instead.
    - Before: "## How we prove it"
    - After: "## Testing and validation"
20. **Italic subtitle under the title.** [structural] "*Spring term - draft for staff review*". Fold it into the opening paragraph.
20a. **Tagline under the title.** [structural] A plain line under the H1, or a byline, that sells the document: "How we ship camera flow at 40% of today's size, and keep every number inside a stated accuracy". It joins two claims with "and", names a result before the reader has the context, and says nothing the first paragraph doesn't. The checker flags a one-line paragraph of six or more words with no final period right under an H1. A short plain label is fine ("A codec for the camera flow in our packages"). Better, no subtitle.
    - Before: "# OFC\n\nHow we ship camera flow at 40% of today's size, and keep every number inside a stated accuracy"
    - After: "# OFC, the Optical Flow Codec" and the first paragraph states the size.
20b. **Tricolon fragments and bold lead-ins in a list.** [structural] "**Smaller.** ... **Accurate.** ... **Easy to open.**" Three bold one-word labels, each over a sentence, read as a pitch. Write the three facts as ordinary sentences, in the order a reader needs them. The checker only sees this when the bold survives, so check Markdown, never text with the tags stripped.
20c. **Claim swapped for a claim.** [discourse] Cutting a sentence you can't support and putting another unsupported sentence in its place ("It is the biggest stream we ship."). Every sentence about the world traces to the source or a measurement. If nothing supports a replacement, leave the gap.
20d. **Generic contrast filler.** [discourse] "It is smooth in some places and sharp in others." A balanced pair that fits any image, any dataset, any process. Replace it with the measured fact it stands in for, or cut it.
21. **Repeated table column headers.** [structural] Re-explaining sourcing in every table ("Oven hours (March actual)"). Establish sourcing once in prose and use plain headers after.
22. **Backticks on non-code.** [structural] Table names, Slack channels, config keys styled as code. Backticks are for code, paths, and commands.
23. **Parenthetical data dumps.** [structural] "(3 vans, 11 routes, 90-minute delivery windows)". Weave it in or give it its own sentence.
23a. **Parenthetical asides in bulk.** [structural] Beyond data dumps: if an aside is worth saying, make it part of the sentence. If not, delete it. More than a couple of parentheticals per page is a tell.
23b. **Number-stuffed prose.** [discourse] Beyond parentheses: figures sprayed through
    a paragraph until it reads like a bill of materials. Editorial practice
    gives usable caps. In a report, spec or results doc, up to three values
    belong in prose. A table takes four to twenty. Past twenty, use a
    chart. A memo, letter or postmortem keeps its figures in prose
    and uses a table only for a real comparison. At most three
    figures go in a sentence, and only when they form one comparison. A
    prose paragraph gets about twelve digits, counting dates. The cap is on
    running prose, so enumerated measurements in a list or table are exempt.
    - Before: "Over 14 market days this spring the stall sold 1,840 loaves, took back 212, gave 96 to the food bank and threw out 37, against 1,410 sold in 12 days last spring."
    - After: "Spring sales were up about a third on last year. Returns, donations and waste are in the table."
23c. **False precision, and hedged precision.** [discourse] "About 3,418" is a
    contradiction. It's either about 3,400 or it is 3,418. A derived number
    gets no more significant figures than its least precise input, so an
    estimate built from estimates rounds to two. Decimals on a percentage
    need a denominator over 100. Under about 50, give the fraction ("5 of
    12") and skip the percentage.
    - Before: "Each ride drains about 3.47% of a battery, so the fleet needs an estimated 1,283 swaps a week."
    - After: "A ride uses about 3.5% of a battery. At that rate the fleet needs roughly 1,300 swaps a week. The working is in the appendix."
23d. **Restating table values in prose.** [discourse] Let the table hold the values
    while the prose names the takeaway. If the prose walks every cell,
    delete the table or delete the prose.
    - Before: "Holds wait 4.2 days at Eastgate and 11.6 days at Millbrook, and the other five branches fall between 5.1 and 7.3 days."
    - After: "Millbrook's holds wait nearly three times as long as Eastgate's. The table has every branch."
23e. **When the inline number is right.** [discourse] This is the counter-rule.
    Stripping specificity is the bigger risk, because it makes writing
    worse. Keep the exact figure in prose when the document rests on it
    (the SLO, the limit that was hit, the headline result), when someone
    will act on or reproduce it (config values, thresholds, versions,
    timestamps, money on an invoice), when the margin is the point ("312 of
    the 320 lockers"), or when precision itself is the message. Every claim
    of change gets exactly one number. Zero is as much a defect as five.

23f. **Facts interlaced through a story.** [discourse] A ticket or status
    writeup where every clause carries an ID, a version, a config key, a
    count or a link. Each fact is right, but the reader can't find the
    story under them. Tell the story in plain prose and move the specifics
    to a list at the end. Every fact survives the move.
    - Before: "Since v4.12.1 the `reminder_send` job (BK-2291) double-sends to about 140 of 2,300 members on the `nightly-eu` cron, per the 3 Oct logs at https://logs.example.com/q/88, and BK-2240 already touched `send_window_min`."
    - After: "Some members get the same class reminder twice. It started with the last release and only affects the nightly European run.

      Details:
      - Version: v4.12.1
      - Job: `reminder_send` on the `nightly-eu` cron
      - Affected: about 140 of 2,300 members
      - Logs (3 Oct): https://logs.example.com/q/88
      - Related: [BK-2291](https://tracker.example.com/browse/BK-2291), [BK-2240](https://tracker.example.com/browse/BK-2240) (changed `send_window_min`)"
23g. **Ticket links shown as URLs.** [structural] "Fixed in https://tracker.example.com/browse/BK-2291." A ticket reads as its id. Put the URL in the link target so only the id shows: "Fixed in [BK-2291](https://tracker.example.com/browse/BK-2291)." The same goes for GitHub issues and pull requests.

23h. **PR as a war story.** [discourse] "We first sorted stalls by signup time, which broke on ties; after the review we switched to the vendor list and then found the page cached old draws." A reviewer needs where the change stands: "Assigns stalls from the office's vendor list and clears the page cache after each draw." The commits hold the path.

23i. **Fact-filled PR.** [discourse] A description with per-week tables, every stall count from every trial draw and the timing of each run. Keep the figure a reviewer acts on: "All tests pass; three trial draws on last month's list matched the office's assignments." Link the rest.

23j. **Untracked open items.** [discourse] A "Still open" list of work with no ticket behind it. Fix each item in the PR, drop the process steps, and file the real follow-ups: "Wednesday draws: [MKT-88](https://tracker.example.com/browse/MKT-88)." A limitation of the code stays as one line.
23k. **Example piles.** [discourse] "A stall can sell produce, such as apples, pears, plums or quinces." One example lands. Three or four is a list the reader skims past. Give one, or none when the term is plain.
    - Before: "Vendors bring fixtures such as tables, awnings, crates and chalkboards."
    - After: "Vendors bring their own fixtures, down to the awning."
23l. **Identifiers in explanatory prose.** [structural] Enum values, record ids, field names and file names quoted into a sentence that's explaining something. The reader has to decode each one. Name the thing by what it does. Keep an identifier only when the reader has to type or search for it, and then once.
    - Before: "Each stall is a `StallSlot` row in `stalls.db`, with `kind=2` for food and `kind=3` for crafts."
    - After: "Each stall is a row in the market database, with a flag for food or crafts."
23m. **Paths and URLs as link text.** [structural] "The layout is in `docs/stall-map.md`", or a bare URL in a sentence. Name the target and hide the address in the link: "The [stall map](https://market.example.com/stall-map) has the layout." This is 23g for every link, not just tickets.
24. **Tilde approximations.** [lexical] "~30%" in prose. "About" or the plain number, and sparingly.
24a. **Dates and statuses baked into sentences.** [structural] Parenthetical dates and status tags sprinkled through prose read like a changelog bot and go stale the moment the ticket moves. They're especially common in ticket descriptions and status writeups. State the fact and link the ticket for its live status. Keep a date only when the date itself is the point.
    - Before: "The lane-closure form was rebuilt under PERMIT-77 [DONE] and the fee refund work (in progress) should wrap up by 2026-11-30."
    - After: "PERMIT-77 rebuilt the lane-closure form. The fee refund work is tracked in PERMIT-81."
25. **Small "Key Statistics" tables** [structural] that should be a sentence.
26. **"X is what does Y" reveal.** [structural] "The evening prep shift is what closes that gap." Just say what it does.
27. **Symmetric bullet lists.** [structural] Every item the same length and structure. Real lists are lumpy.

27a. **Setup-payoff sentence pair.** [structural] A short framing sentence whose only job is to introduce the next sentence: "The ordering matters. Lab periods are placed first...", "Two things matter here. First...", "The reasoning is simple. X because Y." The frame adds no fact. It stalls the reader for a beat of anticipation. Fold the framing word into the content sentence, or cut it. Once per document is a rhetorical choice. A habit of it is generated cadence.
   - Before: "The fix was small. Returned books with a hold on them now go straight to the holds shelf instead of the sorting cart."
   - After: "Returned books with a hold on them now go straight to the holds shelf instead of the sorting cart."

27b. **Workhorse metaphor overuse.** [lexical] One term drafted for every instance of a concept: every checkpoint is a "gate", every API a "surface", every dependency "rides" something. Each use is fine alone. The density is the tell. Keep the term where it's established vocabulary (GA gate), and name the concrete thing elsewhere (exit condition, prerequisite, check).
   - Before: "Three gates recur. The tasting gate is... The allergen-label gate is..."
   - After: "Three checks recur. The tasting panel is... Allergen labels match the recipe card for N batches in a row..."

27d. **Clipped-declaration paragraph openers.** [structural] Every paragraph opens with a short assertive declaration, then the elaboration: "Late orders get a phone call. When a cake..." / "Holidays are handled. A closed day..." One is fine. A section of them reads generated. Open with a full sentence that says the actual thing. The detector fires `clipped-openers` when more than half of six or more paragraphs open this way. No human document in the baseline corpus goes past 0.44.
   - Before: "Late orders get a phone call. When a cake order comes in less than 48 hours before pickup, someone rings the customer to confirm."
   - After: "Someone rings the customer to confirm any cake order placed less than 48 hours before pickup."

27c. **Authorless spec voice.** [discourse] Specifications and design docs written with no author present: every choice appears as passive fact ("X was chosen", "the design has Y") and "I"/"we" never occur. Real specs have authors who decided things: "we chose SQLite", "I rejected a shared spreadsheet because", "we'll check this during the pilot week". Use first person for decisions, opinions, and commitments. Keep plain declaratives for how the system behaves.
   - Before: "The timetable is generated nightly. Manual overrides are not supported in the first release."
   - After: "We generate the timetable nightly. I left manual overrides out of the first release because no teacher in the pilot asked for them."

27e. **Parallel label openers with a contrast label.** [structural] A run of paragraphs or bullets that all open `Label: list, of, items`, where one label is a stiff contrast pair like "Estimated rather than measured", "Known vs unknown", "Measured, not projected". The symmetry is the tell. The contrast label is the worst part, because no one says it aloud. Thread the items into prose that says where each number came from, or keep one label and drop the rest.
   - Before: "Known: 14 routes, 38 couriers. Unknown: holiday volume, locker faults. Assumed, not timed: the 6-minute handoff."
   - After: "We know the network runs 14 routes with 38 couriers. Nobody has timed the 6-minute handoff yet, and holiday volume and locker faults are open questions."

27f. **Even section weight.** [structural] Every section the same size, every topic
covered to the same depth. A person writes long about the part that was
hard and skips what didn't need saying, so you can find the real problem by
looking at which section got the most room. Uniform coverage is what an
outline looks like once someone has filled it in.

27g. **Template skeleton.** [structural] Two documents on unrelated topics with the same
section sequence. Models reuse discourse structure across topics, and people
don't. Read your headings alone. If they'd fit any other document of the
same genre, the skeleton is generated even when every sentence has been
rewritten. This tell survives word-level editing. That's why structure gets
fixed before sentences.

27h. **Everything resolves.** [discourse] The document opens with a thesis, supports it,
and closes with everything settled. Real technical documents leave threads
open: an unanswered question, a decision deferred, a number nobody has
measured yet. Say what's still unknown and stop there.

27i. **Parallel heading shapes.** [structural] Headings that are all the same grammatical
form, often "X and Y" pairs. Human headings are lumpy: a noun phrase, then
a question, then a two-word label.

27j. **Thematic breaks as section glue.** [structural] A `---` rule between every section.
A chat-rendering habit exported into documents. Headings already separate
sections.

27k. **Missing human artifacts.** [discourse] Things models don't produce and people do:
a TODO left in place, an internal name used without introduction, a
reference to shared context ("since the incident last month"), a dependency
quirk noted in passing, an estimate that is round because nobody measured
it. Don't manufacture these, but don't sand them out of a draft either.

27l. **Counted structure.** [structural] A sentence announces a tally ("Late
returns hurt the branch in three ways") and later sentences walk it with
ordinals ("The third cost is..."). It's slide-deck scaffolding in a
paragraph. Name the items and let the reader count. No regex catches it
cleanly: "ran it three times. The third run" and "the fourth quarter" are
ordinary prose with the same shape. It stays a judgment call. Paragraphs
that open "The first is...", "The second is..." in a piece built on a
short list of problems are a deliberate structure and get no flag.
   - Before: "Late returns hurt the branch in three ways. They block holds. They tie up the desk. The third cost is the fines nobody pays."
   - After: "Late returns block holds and tie up the desk. Nobody pays the fines on them."

27m. **A reason on every fact.** [discourse] Each statement arrives with its
justification attached: "because", "so that", "which matters when". One
reason, where a reader would ask why, is good writing. A reason on every
fact reads as a document defending itself to a grader. People state most
facts flat and explain the one or two a reader would question or be
tempted to change.
   - Before: "Orders close at 2 p.m. so the bakers can plan the evening bake. Pickup runs until 6 because the shop shuts at 6:30. We text a reminder at noon, since most missed pickups are people who forgot."
   - After: "Orders close at 2 p.m. and can be picked up until 6. The shop shuts at 6:30. We text a reminder at noon because most missed pickups are people who forgot."
   - The other facts stay. The reasons for the cutoff and the pickup time go because no reader would ask for them. Keep a reason a reader would ask for.

27n. **Planted loose ends and planted honesty.** [discourse] Admissions,
asides and open threads placed to look authored: "one route still puzzles
me a little", "I'll own that mistake", "I still can't account for the
third Tuesday". Each is plausible alone. When there's one per section and
every one is harmless or already resolved, they read as staged. A writer
told which tells to avoid tends to add this texture on purpose. 27k still holds: keep
the real loose ends the source has. Never add one. An admission
belongs only if a reader would act differently because of it. Then it
states the fact.
   - Before: "The vans mostly turn up when they should. I'll admit the Thursday route still puzzles me a little, but it hasn't caused any real problems."
   - After: "The vans mostly turn up when they should."
   - The Thursday aside goes because it settles itself in the same breath. No reader would act on it. The hedge stays because it's a claim about the vans.

27o. **Every anomaly explained.** [discourse] Each odd number gets a tidy
cause, often credited to a different helpful colleague: "the March dip was
the roadworks, as the front desk pointed out, and the caretaker traced
August to the door counter". Real data has bumps nobody explained. Real documents say so
or leave them out. When every outlier resolves, the document reads as
written backward from the answers. Explain the anomalies a reader will ask
about, give a cause only where someone found one, and name a person only
when the reader might need to ask them.
   - Before: "Visits dropped in March because of the roadworks, as Irene at the front desk pointed out. The June spike was the summer reading launch, and the caretaker traced the August dip to the broken door counter."
   - After: "Visits dropped in March because of the roadworks. The June spike was the summer reading launch. The August dip came from the broken door counter."
   - The causes stay because someone found them. The names go because the reader has no reason to ask Irene or the caretaker.

27p. **Stories that resolve on cue.** [discourse] 27h at the scale of an
anecdote. An incident or example comes in three tidy beats (problem,
insight, fix). The fix works at once. A lesson closes it. Real
incidents have dead ends, partial fixes and causes that are only ever
probable. Tell it the way it went. Include the part that didn't
work.
   - Before: "Last spring the hold shelf overflowed every Monday. Then we noticed weekend returns were being shelved first. We swapped the order, and the overflow stopped overnight."
   - After: "The hold shelf overflowed every Monday last spring, when weekend returns were being shelved first. Swapping the order stopped it overnight."
   - When the source has no dead end, the fix doesn't add one. It drops the narrated beats ("Then we noticed") and tells the story flat.

27q. **Punchline closers.** [structural] A paragraph of explanation ends on
a short line that turns it into a moral: "New van, old habits." "Speed
isn't service." "If it's close, we hold it back." It's a
columnist's kicker. End on the last fact, or on what was decided. A short
closing sentence alone isn't the tell, since people end paragraphs on
short sentences all the time. The tell is a line that generalizes and
adds no fact the paragraph didn't already give. The checker's
`closing-kicker` catches the stock shapes ("simple and free", "That's the
whole point", "is the part they can bake"). The rest need a reader.
   - Before: "We tried same-day delivery for a month. Half the orders came in after the van had left, and drivers spent the afternoon on single drops. Speed isn't the same as service."
   - After: "We tried same-day delivery for a month. Half the orders came in after the van had left, so drivers spent the afternoon on single drops."

27r. **Literary similes in technical prose.** [lexical] "The rota is a
contract the way a handshake is one", "the queue fills like a bath with
the plug in". A crafted image in a spec makes the reader translate it
back. When technical writers reach for a figure of speech, it's a worn one
("bottleneck") used as a term. State the property the simile points at.
   - Before: "The waitlist works like a coat check: you hand over your name and trust that someone will call it."
   - After: "You give your name to the waitlist and wait for someone to call it."

27r2. **Mannered phrasing and coined labels.** [lexical] A figure of
speech where a literal phrase exists ("a dial worth turning" for a
setting worth changing, "earns its keep" for still matters), and a coined
name for an ordinary observation ("the acceleration trap"). Anthropic's
guide to prompting its newest models gives the same rule: use the literal
phrase when one is available. The checker flags a few stock phrases and
`concept-label`. The rest need a reader.
   - Before: "Teams fall into the reminder trap: each new text gets read less."
   - After: "Each reminder text gets read less than the one before."

27s. **Numbers that cross-check perfectly.** [discourse] Every figure agrees
with every other. Parts sum exactly to the total and every percentage
matches its count to the decimal. The before and after differ by a round
amount. Real figures come from different sources and dates and often don't
quite reconcile. The writer says why. Keep a real mismatch and its reason.
Never adjust a figure to make a sum close. Never invent one.
   - Before: "Of 1,200 members, 720 (60%) booked online, 360 (30%) by phone and 120 (10%) at the desk."
   - The After shows what figures from separate logs look like in a different source. It isn't a rewrite of the Before, whose figures stay as they are if they're real.
   - After: "The booking system logged 1,140 online bookings last term. The phone log shows 410 calls. Because some of those calls changed an existing booking, the two figures don't add up to one total."

27t. **Every slot filled.** [structural] A template where every field holds
something. Every risk has a mitigation, every goal a metric and every open
question an owner and a date. Real filled-in templates have an empty
section, a "TBD", an "n/a" and one section that runs long. When the
source has nothing for a slot, mark it TBD or cut the section. Don't fill
it to make the form look finished. This is 27f and 27g at the level of
fields.
   - Before: "Risks: vendor delay (mitigation: second supplier). Staff turnover (mitigation: cross-training). Budget overrun (mitigation: monthly review)."
   - The After shows the same list from an author with no plan for turnover. It isn't a rewrite of the Before. The Before stays as it is if every mitigation is real.
   - After: "Risks: vendor delay (mitigation: second supplier). Staff turnover (mitigation: TBD). Budget overrun (mitigation: monthly review)."

## Overcorrection

The failure mode on the other side. These read worse than the AI tells they
replaced, and they're what humanizing tools and "write how you talk"
prompts actually produce.

28a. **The staccato stack.** [structural] "The menu changed. Orders fell. Panic
followed." It's sermon rhythm with no thought behind it. Human rhythm
bounces between a fragment, a long subordinated sentence and a flat
declarative. The repair for monotone medium sentences is variation, and
shortness alone isn't variation. The detector fires `staccato-run` on four
or more sentences of seven words or fewer in a row, fragments included,
and `--diff` reports one that a revision created. Wikipedia's Signs of AI
writing and the avoid-ai-writing skill now list this over-correction,
sometimes called humanizer voice, as a tell of its own.
   - Before: "The menu changed. Orders fell. Panic followed."
   - After: "Weekday orders dropped by a third when the menu changed, and the staff panicked."

28b. **Broetry.** [structural] One sentence per line, blank line between, building to a
lesson. Reads as generated now regardless of who wrote it.

28c. **Thesaurus salad.** [lexical] Synonym-swapping to move the statistical
signature. Technical phrasing comes out subtly wrong and the meaning drifts.
Commercial humanizers do this, and it degrades technical writing worst.
Rewrite the sentence from its point. Never swap words in place.

28d. **Forced casualness on a formal skeleton.** [discourse] Contractions and slang
sprinkled over template structure. A document that is formal in shape and
chummy in diction reads worse than either one alone.

28e. **Deliberate typos and lowercase.** [lexical] Fools weak detectors, fools no
reader, and in technical writing just reads as careless.

28f. **Padding in place of the banned word.** [discourse] The buzzword comes out and
filler goes in: "leverage" becomes "makes use of ... in order to help", "robust"
becomes "should hopefully provide a reasonably stable base", and a claim gets
wrapped in "It should probably be noted that" or "in a number of places". The
sentence is longer, says less, and no longer trips the word list. The recipe
asks for hedges you mean, so a single one is fine. Throat-clearing, vague
quantities and three hedges in one sentence aren't. The checker flags those
as `throat-clearing`, `vague-quantity` and `hedge-stack`.
   - Before: "The co-op's delivery sheet has been meticulously streamlined."
   - Padded: "It should probably be noted that the delivery sheet has been made somewhat simpler in a number of ways, which may help drivers."
   - After: "The delivery sheet is now one page, sorted by route." (Or, if the source doesn't say what changed: "The delivery sheet is shorter.")

## Meta

28. **Chatbot residue.** [lexical] "I hope this helps", "Would you like me to", "Certainly!".
29. **Restating the prompt** [discourse] before answering it.
30. **Sycophancy.** [lexical] "Great question!", "You're absolutely right".
31. **Knowledge-cutoff phrasing.** [lexical] "As of my last update", "details are not widely documented".
32. **Placeholder leakage.** [lexical] "[Your Name]", unfilled template slots.

33. **Correction residue.** [discourse] A document revised after a
    correction keeps a denial of the old, wrong claim: "The SDK doesn't use
    CBR" survives from a draft that said it did. A reader who never saw the
    mistake meets an argument with nobody. When revising after a correction,
    state only the current fact. Keep a negation only when a reader is likely
    to hold the wrong belief independently (a live misconception, a rejected
    option), not because an earlier draft or the conversation did.
    - Before: "The SDK doesn't use NVENC's CBR mode. The picture uses VBR with the average and peak both set to 20 Mbps."
    - After: "The picture uses NVENC's VBR mode with the average and peak both set to 20 Mbps."
    - Before: "Segmentation: zstd per frame, not video."
    - After: "Segmentation: zstd per frame."

## On the shelf life of this catalog

Lexical tells decay from both ends. The 2023-24 vocabulary (delve, tapestry,
realm, beacon) collapsed after the backlash. Models suppress those words now
and people picked some of them up. Their absence proves nothing, and their
presence increasingly points to an old model more than to a model at all.
The mid-2024-25 wave (align with, enhance, highlighting, showcasing,
emphasizing) is the current one. Keeping stale words banned is harmless,
because they cost nothing in a document that wasn't going to use them. Just
don't expect the word list to do the real work.

The current wave, the one Claude-era text shows, adds leverage,
multifaceted, steady, matters and "quietly" as a magic adverb that makes
an ordinary fact sound like an insight ("the team quietly shipped").
Excess model vocabulary is mostly verbs, about two thirds of it by Kobak
et al.'s count ([Science Advances,
2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219543/)), so the checker
weighs a banned verb above a banned noun. Claude has its own fingerprint
too. A study of model idiosyncrasies
([arXiv 2502.12150](https://arxiv.org/html/2502.12150v2)) found it leans
on "according to", "based on" and "here", and its drafts leak their
reasoning ("I want to be exact about my own role here"). The em dash is
still a live Claude tell: Wikipedia's [Signs of AI
writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
cites a 2026 study in which Claude was the only model that used em dashes
more often than professional writers. One dash proves nothing, so the
checker judges dashes by their rate across the document.

The structural tells hold up better. They include trailing participial
clauses, negative parallelism, copula avoidance, even section weight, flat
sentence rhythm, no hedging and no author. Reinhart et al. (2025) measured
GPT-4o at 5.3x the human rate for participial clauses and 2.1x for
nominalizations. Those were the two largest gaps they found. Both survive
lexical editing, so they matter more than the word list.

The checker sorts its rules into tiers. P0 rules (contrast frames,
slogans and kickers, staged run-ups, corrections aimed at nobody) are
worth fixing on sight. Weak rules (dashes, curly quotes, stacked hedges)
count only inside a cluster, since careful human writers use each of them.
`authorless` and `no-hedges` are advisory. Passives aren't flagged at all:
Geoffrey Pullum's [Fifty years of stupid grammar
advice](https://pullum.ppls.ed.ac.uk/50years.pdf) shows how often the
passive is the better choice, and how often the people who ban it can't
recognize one.

Some shape metrics separate weakly, so the checker counts them only
alongside other findings: a nominalization rate past the human corpus,
paragraphs and sentences of near-uniform length, and, with the optional
`diversity` package, part-of-speech templates repeated more often than
in the author's own writing. Trailing participial commentary (", ensuring
...", ", highlighting ...") and copula stand-ins (serves as, stands as,
plays a crucial role, a testament to) are scanned directly, since GPT-4o
uses present participial clauses at 5.3 times the human rate ([Reinhart
et al.](https://arxiv.org/html/2410.16107)). There's deliberately no rule
that low vocabulary variety means a model: generated text often has
higher type-token ratios than people's.

One caution the sources agree on: no single instance convicts. Every item here
has a legitimate use. Detectors flagged Paul Graham's 2013 essay at 90% AI
because polished low-surprise prose looks generated. Look for three or four
tells converging before rewriting anything.

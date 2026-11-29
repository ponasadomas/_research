# Research steps: what was done, and how to repeat it

Written 2026-11-20, after the first full run (the mothers' crowd, niche `baby-development`).
Words are used as in `glossary.md`. The rule these steps follow is "The five steps of
research" in `~/GitHub/_home/playbooks/new-niche.md`. The commands for each step are in
`_tools/README.md`.

## The steps

"Done this time?" is about the first run. "On command" says what has to exist so that the
step is started with one command and can go wrong in fewer ways.

| # | Step | Purpose | Done this time? | Who | How it becomes repeatable on command |
|---|---|---|---|---|---|
| **1** | **Pick the crowd** | | | | |
| 1a | Name the crowd and list its places | Fix where people gather, with nothing else decided | Yes: 22 subreddits | Owner | A short form the owner fills in: the crowd's name and its places. Nothing else is asked |
| 1b | Collect each place whole | Have everything on disk, so nothing is ever chosen by a keyword | Yes, through the archive's API (slow) | Script | Skill `collect-source`: one command per source, from downloaded dump files. Ends with a count of posts and replies per place |
| **2** | **Map reading** | | | | |
| 2a | Draw a random sample | A fair, repeatable set of posts | Skipped | Script | `draw_sample.py`, already general. The command records pool size and seed |
| 2b | First small map reading | Find out what this crowd keeps stating, in free words | Skipped | Readers | Brief exists as a draft (`new-and-expecting-mothers/_work/2026-11/map/`). Needs a checker and to be run once |
| 2c | Agree the columns and a subject list | Turn free words into fixed values, so many readers can be counted together | Skipped | Supervisor drafts, owner agrees | A script that lists the most frequent free labels and stated facts; the owner strikes and adds |
| 2d | Large map reading | Describe every post of a large sample | Skipped | Readers | The reading runner with the map brief and map checker |
| **3** | **The map** | Show what the crowd writes about, in which situations, how often, where paying shows up | Skipped | Script | One counting script that makes the map page from the map reading |
| **4** | **Choose a niche** | Put a subject and its range in one line, with counts behind it | Done without a map: the subject was named first and the range was set by the owner afterwards | Owner | The owner writes the line in `library/niches.md`; `check_definition.py` then refuses any brief that does not carry it |
| **5** | **Deep reading** | | | | |
| 5a | First reading | See what on-niche posts look like before fixing any list | Yes: 1,500 posts | Readers | Runner and checker exist. The brief must take the definition from `niches.md`, not from its own text |
| 5b | Draft the pattern list | Name what on-niche posts are about | Yes: 12 patterns and "none" | Supervisor drafts, owner agrees | A brief for one agent that drafts the list from the first reading's one-line descriptions |
| 5c | Test the pattern list | Know how well two agents agree, and how many posts fit none | Yes: three coders, 30 shared posts | Coders | Runner and checker exist |
| 5d | Trial of the main brief | Catch a brief that marks too much or too little, and choose the effort | Yes | Readers | Built into the reading runner as "first block is the trial"; the runner prints the trial's shares and waits |
| 5e | Main reading | Mark, tag and quote a large random sample | Yes: 20,000 posts, then 12,534 read again | Readers | `run_pass.sh`, general. Blocks are cut in shuffled order, so it can stop anywhere |
| 5f | Counts page | Posts per pattern, per stage, per border | Yes | Script | `count_patterns.py`, general |
| 5g | Digests | Find the forms inside each pattern | Yes: 34 | Digest readers | `make_digest_shares.py`, `run_digests.sh`; the brief still names the niche in its text |
| 5h | Sections | One short page per pattern | Yes: 26 | Section writers | `run_sections.sh`; same remark on the brief |
| 5i | Findings and her words | A main page a person reads in one sitting, and one page per pattern in full | Yes, twice: first by one writer (unreadable, see the post-mortem), then by 14 | Findings writers | One writer per pattern and one for the parts that cut across; a numbers sheet per writer made by script; `join_findings_parts.py` joins them. Briefs: `baby-development/_work/2026-11/findings-parts/`. To do: make this the `write-findings` skill's own procedure |
| 5i-2 | Findings per group of stages | When the findings show that the stages differ so much that each needs its own avatar: the same findings, cut by stage | Yes, 2026-11-24: three ages (under 12 months, 12 to 24 months, 24 to 48 months), 13 pattern writers and one for the openings; no post read again | Script, then findings writers | `count_forms_by_stage.py` (each form's posts per group, from the digests' post lists), `make_stage_numbers.py`, `make_stage_opening_numbers.py`, `verify_stage_part.py` (every form placed once, sums, and every quote from a post of its group), `join_stage_parts.py`. Briefs: `baby-development/_work/2026-11/findings-by-age/`. To do: cut by stage from the start, so the sections are never written across stages |
| 5i-3 | Before she wrote | Know the moment people ask for help, so an avatar's scene is a common one and not one we find moving | Yes, 2026-11-27: all 978 posts on the niche at 4 to 11 months, six readers; no keyword. Done after two avatars were written, which is why the second had a staged scene | Readers, then script | `_tools/before_she_wrote.py` (`split`, `check`: every post once, every quote word for word), `_tools/before_she_wrote_group.py` (sorts the notes into groups by word rules; the rules are for this niche and are to be made a reader's field). Brief: `baby-development/_work/2026-11/before-she-wrote/brief.md`. Page: `findings/before-she-wrote-<group>.md`. To do: have the main reading record these three things per post, so no post is read again |
| 5i-4 | Around the niche | Know how large the rest of her life is beside the niche's subject, so an avatar is not built from the niche's posts alone | Yes, sizes only, 2026-11-28: at birth to 3 months 372 posts are on the niche and 935 near it (her own state 317, sleep 300, feeding 169). Found after two avatars were written | Script; then readers, if the forms and sentences are wanted | `_tools/count_near_by_group.py`. Page: `findings/around-the-niche-<range>.md`. Done for birth to 3 months on 2026-11-28: six readers note each post (`_tools/around_niche.py`), three writers sort one subject each into forms (`_tools/around_niche_part.py` tests placement, counts and sentences); briefs in `baby-development/_work/2026-11/around-niche-birth-to-3-months/`. Done for 12 to 18 months on 2026-11-29 (four readers, three writers; `_tools/around_niche_join.py` joins the parts). 4 to 11 months (1,494 posts) is split for ten readers in `baby-development/_work/2026-11/around-niche-4-to-11-months/`, not yet read. An avatar is not written before this step is done for its age: the first avatar for 4 to 11 months was, and has no nights in it |
| 5i-5 | The avatar | One person a writer can write to, per age | Yes, 2026-11-29: three avatars, each accepted by the owner only when written as a chain | Supervisor writes; a script checks | Skill `write-avatar` in `~/GitHub/_home/.agents/skills/`. Order: findings (5i-2), before she wrote (5i-3), around the niche (5i-4); then split the largest pattern by what its questions are about, choose the centre, work out her chain of cause and effect, write her in the locked voice, count the posts behind every scene. Fresh writer agents missed the voice three times |
| 5j | Owner reviews | Nothing counts as known until the owner has read it | Yes, 2026-11-23: the main findings page. The owner's remark: clear, a long read, the counts are small | Owner | A line on the page: "Reviewed by the owner: <date>" |
| | **After research: the avatar** | Who she is, from the reviewed findings | Not yet | Avatar writer | Skill `write-avatar` |

### What "on command" needs overall

| Piece | State |
|---|---|
| Skill `collect-source` | Planned, not built |
| Skill for the map (steps 2 and 3) | Not built; one draft brief |
| Skill `continue-research`: runs the next unfinished job of a niche until done or usage runs out | Planned, not built; the runners under it exist |
| Briefs as templates that take the definition, the pattern list and the stage list as inputs | Not done: every brief still has the mothers' crowd written into it |
| One queue file per niche that says which step is next and how far it is | Not built |
| A second crowd run through all of it | Not done. Until then nothing here is proven general |

## Post-mortem of the first run

What went wrong, what it cost, and what stops it next time. "In place" means the fix exists
today; "to do" means it does not.

### Mistakes in the order of the work

| # | Mistake | What it cost | What stops it next time | State |
|---|---|---|---|---|
| 1 | The niche was named before any map existed, in October even with a product in mind | The October round was unusable for conclusions | The five steps: a niche is chosen from a map | Rule in place; steps 2 and 3 not built |
| 1a | The first avatar's centre was hard behaviour, which is not the niche's subject. The owner asked "how is this connected to development?". That was a question about where the niche ends. The supervisor answered it with a product: it picked the next avatar's centre from what a quiz answers | Two avatars written and withdrawn; the second sounded like the product, and the owner noticed. An avatar shaped by a product cannot tell us what to sell | Owner, 2026-11-26: the niche dictates the avatar, the avatar dictates the product. The niche was cut to birth to 18 months, from the posts alone. An avatar's centre is the largest finding about the niche's subject; other large findings stay at their true size; no wish is made up. No product is read before an avatar exists (`_home/playbooks/new-niche.md`, "Before the findings are written"; `write-avatar`'s `AVATAR-FORMAT.md`). The first fix, of 2026-11-25 ("hold the offer against the patterns", a "Built around" column), was the mistake and is withdrawn | In place; not yet run from the start |
| 2 | A keyword list, written by us, decided which posts anyone read | Same | Samples are random. No keyword chooses what is read | In place |
| 3 | The age limit (24 months) was copied from an old brief into the new one; the owner meant 48 | 12,534 posts read twice; a day | The definition lives in one place, the owner confirms it, the runner checks it | In place |
| 4 | Each "definition" I wrote added things only the research can know (her problem, who she is) | Three rounds of correction | A definition is the subject and its range, nothing else | In place |
| 5 | No run-book was kept while running | The owner could not see where we were | The run-book and this page are updated as part of each step | In place |

### Mistakes in sampling and counting

| # | Mistake | What it cost | What stops it next time | State |
|---|---|---|---|---|
| 6 | A "random" check sample was drawn from the already filtered pool and presented as a fix | A wrong reassurance | Every sample states its pool; the pool is the whole crowd | In place |
| 7 | Shares were dealt in date order | 4,500 posts read that cannot be used for counts | Blocks are cut in shuffled order | In place |
| 8 | Quotes were counted instead of posts (October) | Counts that showed nothing | Counts are of posts | In place |
| 9 | "Paid for something" is counted in two places that disagree (138 and 173) | An unclear number on the findings page | One place counts it: the reader's `paid` column. Digest readers do not count it again | To do |
| 10 | Promotional, fictional and AI-written posts sit in the counts | Slightly inflated counts | A column for what kind of post it is, filled by the reader | To do |
| 11 | The same text posted to two subreddits is counted twice | Slightly inflated counts | Drop repeats when the sample is drawn (same author and title) | To do |
| 12 | The two halves of the range were read under two briefs by different readers | A jump at 24 months may partly come from that | One brief for the whole range from the start, which mistake 3 prevented | Follows from 3 |
| 13 | Posts were read without the poster's later replies, because fetching them was slow | Thinner material for most posts | Collect replies in bulk before any reading starts | Rule in place |

### Mistakes in sending agents

| # | Mistake | What it cost | What stops it next time | State |
|---|---|---|---|---|
| 14 | Model and effort were written into a script | Would have sent agents nobody agreed to | Runners take them as arguments; the owner is asked each time | In place |
| 15 | A checker was tested only on a made-up short example; it failed on quotes that run over several lines | 14 digests redone for nothing | Test every checker on real output of the step before | Rule in place |
| 16 | A page-wide word limit made section writers clip quotes to fragments | 416 quotes repaired by script | A limit per finding, and "fewer quotes, not shorter ones" | In the brief |
| 17 | I said "about 9" agents before cutting the shares; it was 14 | One extra question | Cut the shares first, then ask with the exact number | Rule: to write into the runner |
| 18 | A new brief made "near" cover two thirds of all posts | Caught in the trial | The first block of every reading is a trial | In place |
| 19 | One findings writer was given 26 sections; it read 2 whole and skimmed 24 through a script | A thinner findings page than asked for | One writer per pattern, each reading only its own two sections whole; one more for the parts that cut across; a script joins them | Done 2026-11-22; to write into the skill |
| 19a | The findings page was written to pass a checker and fit a word limit, not for a person: ages without units, runs of numbers in a sentence, shorthand names, a "But:" nobody could interpret | The owner could not read it; the page was rewritten by 14 writers | The form of 2026-11-21 in `FINDINGS-FORMAT.md` (How many; by stage as a list; In their words; Do not read this as / Some say the opposite), tested by the checker; the brief opens with who reads the page; no word limit | In place |
| 19b | Three times a word limit of mine damaged the writing (clipped quotes, then shorthand) | Two repairs and one rewrite | No word limits on pages. Length is handled by structure: a main page and detail pages | In place |
| 19c | The checker verified only the end of a quote when a bullet named the writer first, and applied the unit rule inside quotes | Writers avoided good quotes | Fixed in the checker; found only because writers reported it, so briefs ask writers to report checker faults | In place |
| 19d | The sections and findings were written per reading (under 2 years; 2 and 3 years), not per stage, so two different parents (a baby under 12 months, a child of 12 to 24 months) were mixed in one text | A second round of 14 writers to cut the findings by age | Decide the stage groups from the counts page before digests are made; digest shares, sections and findings are then cut by stage group | To do |
| 19e | "Told by others" and "feeling" were tagged per share by the digest readers; only 5 of 34 digests list the tags per post | No count of these two per age | The digest brief asks for one line per post with its tags, as it already asks for each form's posts | To do |
| 19f | "Already tried" and "paid" are counted by the reader's column and again, differently, by the digest reader's tag | Two numbers for one thing on the older pages | One place counts each: the reader's column (same as mistake 9) | To do in the digest brief |
| 19g | The checker took "from 11 parents" for an age without its unit, and a bullet opening with a pattern's name in quotation marks for a quote without an id | Two writers stopped on a FAIL that was not theirs | Fixed in `check_findings.py` 2026-11-24; both found because the brief told writers not to work around a checker | In place |
| 19h | A post is tagged with the stage the reader chose, but some say "24 months" under "18 to 24 months", some are tagged by a younger sibling, and a later reply can speak of a later age | The quote-by-stage check passes them; writers caught them by hand | The brief tells writers not to quote such posts; to do: the reader records the stated age as a number beside the band | Partly in place |
| 20 | A finding used a keyword scan for one number | One sentence to remove | The brief says: no number that is not a count of tags | To do |
| 21 | `git add -A` swept a large download into a commit | Cleaned up before pushing | Commit by path | In place |

### Mistakes in how I reported

| # | Mistake | What it cost | What stops it next time | State |
|---|---|---|---|---|
| 22 | Long prose answers | The owner could not follow | Short bullets and tables; one question at a time | In place |
| 23 | Many words for the same thing, and the same word for different things | The owner could not follow | `glossary.md`: one word, one meaning | In place |
| 24 | Work in the background with only status lines | The owner could not tell whether anything was happening | One agent is always shown live in a side pane | In place |
| 25 | A column of free "her words" was counted by exact match and I concluded "she has no fixed words" | A wrong conclusion, withdrawn | No counting of free text; her words come from the quotes | In place |

### What the next run should do differently, in order

1. Run steps 2 and 3 for real: a map reading and a map, before any niche line is written.
2. Turn the briefs into templates that take the definition, the pattern list and the stage list as inputs.
3. Fix the three "to do" counting items (9, 10, 11) in the reading brief and the sample draw.
4. Split the findings step: one writer per pattern group.
5. Build `continue-research` on the runners, with the queue file.
6. Run a second, different crowd through all of it. Only that shows whether this is general.

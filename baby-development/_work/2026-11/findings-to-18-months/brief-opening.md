# Brief: the opening of each age's findings page

The findings of the niche `baby-development` are being written as three pages, one for
each age of the child: birth to 3 months, 4 to 11 months, 12 to 18 months. Thirteen other
writers write one pattern each, per age. You write what opens each page: the limits, and
the findings that cut across the patterns at that age. Working directory:
`~/GitHub/_research`. Write only the one file named under "Your output". No network. Do
not use git. Do not spawn other agents. Never modify any other file.

## Why

The owner will have one avatar (a portrait of the buyer) written for each of the three
ages, and copy written from it for a parent who has already said how old the child is.
Each page must give the picture of the parents of a child of that one age. Earlier pages
were cut at under 12 months and 12 to 24 months; counts per narrower age showed that what
parents write about turns at about 4 months, so the owner set these three ages on
2026-11-25. Children older than 18 months are not part of these pages.

## Who reads it

**The owner, a person, who has not seen the evidence and reads this to decide what to do.**
Write so that every finding can be read alone and understood at once.

## Read first

1. `~/GitHub/_home/.agents/skills/write-findings/FINDINGS-FORMAT.md`: the form and its rules. Whole.
2. `~/GitHub/_research/README.md`: "Research never censors", "Four questions", "Conventions".
3. `~/GitHub/_research/glossary.md`: the words to use.
4. `baby-development/_work/2026-11/findings-to-18-months/numbers-opening.md`: every number you need. Whole. Use the numbers as they are.
5. `baby-development/findings/what-hurts-and-what-she-wants.md`: the page for the whole
   range, reviewed by the owner on 2026-11-23. Whole. Its Limits and its plainness are
   your model; do not repeat its findings, write what holds for one age.
6. `baby-development/_work/2026-11/patterns/patterns.md`: the 13 patterns and what each covers.

For quotes, use the quote records `baby-development/quotes/reddit-sr*.jsonl` and
`reddit-ar*.jsonl` (each has `id`, `post_id`, `quote`), found through
`baby-development/evidence/2026-11/birth-to-48-months/posts.tsv` (columns `post_id`,
`mark`, `stage`, `main_pattern`, `about`, `already_did`, `paid`, `paid_what`). A post's
age is its `stage` in that file. Open nothing in `findings/2026-10/`, `evidence/2026-10/`,
`quotes/2026-10/`, `_work/2026-10/`.

## Background

The niche, set by the owner: the development of a child from birth to 48 months (up to
the fourth birthday). A random sample of 20,000 Reddit posts (twelve parenting subreddits,
1 April to 24 October 2026, no keyword, seed 20261119) was read by agents; 3,811 are on
the niche, each with one main pattern out of 13. All three ages come from one reading, under one brief, so
they may be compared with each other. The subreddits differ by age too. A count is a number of posts tagged by one reader; in a
test three coders agreed on the main pattern for 21 of 30 shared posts, so small
differences mean nothing. Most writers do not say they are a mother: write "parents".
Reddit is not the market. By the child's age: 372 on-niche posts from birth to 3 months, 978 at 4 to 11 months, 577
at 12 to 18 months. The other 1,884 are about older children or state no age and are on
none of the three pages. The edges are the readers' age bands (2 to 4 months, 4 to 6
months), so a baby of exactly 4 months may be on either side. Some texts were posted in
two subreddits and are counted twice. The other limits are on the page for the whole range.

## What to write

`## Limits`: once, for all three pages, in plain bullets: what these pages are, how the
three ages were cut, what a count is, and each thing that weakens a page or that it cannot
tell (from "Background" and from the whole-range page's Limits, shortened to what matters
when reading one age). Say that the three ages may be compared with each other, and that birth to 3 months is the thinnest.

Then three groups, `## Birth to 3 months`, `## 4 to 11 months`, `## 12 to 18 months`, each
with these findings; every heading starts with the group's name and a colon:

1. **What leads at this age.** A table of the 13 patterns at this age, largest first,
   with posts and share. "What it looks like": the plain story of this age in bullets:
   which worries lead, which are nearly absent, and how this differs from the other two
   ages in words. Two or three quotes from the leading patterns.
2. **The child's age inside the group**, only where the picture changes inside the group
   (count from `posts.tsv` by `stage` and `main_pattern` if you need it; say that you did).
3. **Who writes and where.** The subreddits of this age; what writers say about who they are.
4. **What they have already tried.** The count from the sheet; what kinds of thing, from
   the `already_did` column of this age's posts (read it; sort it into a few plain kinds,
   say the sorting is yours, give no count per kind unless you counted every post).
5. **What they pay for.** The count; the kinds of thing, sorted by you from the list in
   the sheet (say so); which rows are not about the child; what is almost never paid for.

## Rules, besides those in FINDINGS-FORMAT.md

- **A quote under an age's heading comes from a post about a child of that age.**
- Always a pattern's full name. No shorthand.
- Every age with its unit, every time. Write ages plainly: "a baby of 7 months", not
  `baby_6_9_months`. Numbers across ages or patterns are a list or a table, never a run
  of numbers in a sentence.
- "What it looks like": plain sentences as bullets. Concrete.
- "In their words": one to three quotes, whole sentences, with the child's age before the
  quote. Prefer the quotes with the most force: the sentence a parent would recognise as
  their own worst moment or their own exact question.
- Closing line as the format says, in full sentences that say what is meant.
- No number that is not in the numbers sheet or counted by you from the tags in
  `posts.tsv`. No keyword scans.
- No word limit. Do not shorten sentences to save room.

## Your output

`baby-development/findings/2026-11/parts-to-18-months/opening.md`:

```
# baby-development: what hurts, and what do they want? By the child's age

**Written:** 2026-11-25 from `evidence/2026-11/birth-to-48-months/`.
**Reviewed by the owner:** not yet

## Limits
...
## Birth to 3 months
### Birth to 3 months: <finding>
...
## 4 to 11 months
...
## 12 to 18 months
...
```

## Check before you finish (both must print OK)

Run from `~/GitHub/_research`:

```
python3 -I ~/GitHub/_home/.agents/skills/write-findings/check_findings.py baby-development/findings/2026-11/parts-to-18-months/opening.md --quotes baby-development/quotes
python3 -I _tools/verify_stage_part.py baby-development/findings/2026-11/parts-to-18-months/opening.md 0 baby-development/_work/2026-11/forms-to-18-months.tsv baby-development/evidence/2026-11/birth-to-48-months/posts.tsv baby-development/quotes @baby-development/_work/2026-11/age-groups-to-18-months.txt
```

The second command, run like this without a group at the end, tests only that each quote
comes from a post of its age. If a checker rejects something that is right, do not work
around it: say so in your report. Then read your file once from top to bottom as the owner
would, and fix every sentence a person could not understand without having seen the evidence.

## Report back (short)

The checkers' output lines, the number of findings per age, and anything in the numbers
that looked wrong or contradictory.

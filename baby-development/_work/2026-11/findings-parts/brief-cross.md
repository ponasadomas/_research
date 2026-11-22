# Brief: the parts of the findings page that cut across the patterns

You write the opening and closing parts of the findings page for the niche
`baby-development`. Thirteen other writers write one pattern each. Working directory:
`~/GitHub/_research`. Write only the one file named under "Your output". No network. Do not
use git. Do not spawn other agents. Never modify any other file.

## Who reads it

**The owner, a person, who has not seen the evidence and reads this to decide what to do.**
An earlier version of this page was unreadable: ages without units ("gone by 3"), runs of
numbers in a sentence, shorthand names for patterns ("the day", "harm"), and a "But:" line
that did not say what it was against. Write so that every finding can be read alone and
understood at once.

## Read first

1. `~/GitHub/_home/.agents/skills/write-findings/FINDINGS-FORMAT.md`: the form and its rules. Whole.
2. `~/GitHub/_research/README.md`: "Research never censors", "Four questions", "Conventions".
3. `~/GitHub/_research/glossary.md`: the words to use.
4. `baby-development/_work/2026-11/findings-parts/numbers-cross.md`: every number you need. Whole. Use the numbers as they are.
5. `baby-development/evidence/2026-11/README.md` and the "Read this first" part of
   `baby-development/evidence/2026-11/birth-to-48-months/counts.md`.
6. `baby-development/_work/2026-11/patterns/patterns.md`: the 13 patterns and what each covers.

For quotes, use the quote records `baby-development/quotes/reddit-sr*.jsonl` and
`reddit-ar*.jsonl` (each has `post_id`, `stage`, `quote`), found through
`baby-development/evidence/2026-11/birth-to-48-months/posts.tsv` (columns `post_id`,
`mark`, `border`, `stage`, `main_pattern`, `about`, `paid`, `paid_what`). You may read the
"Near posts" parts of the sections in `baby-development/findings/2026-11/patterns/` and
`patterns-2-3-years/` for what near posts say. Open nothing in `findings/2026-10/`,
`evidence/2026-10/`, `quotes/2026-10/`, `_work/2026-10/`.

## Background

The niche, set by the owner on 2026-11-20: the development of a child from birth to 48
months. A random sample of 20,000 Reddit posts (twelve parenting subreddits, 1 April to 24
October 2026, no keyword, seed 20261119) was read by agents. Each post was marked yes (on
the niche), near or no; each yes post got one main pattern out of 13. The first reading
wrongly stopped at 24 months; on 2026-11-20 the 12,534 posts that had been marked off or
"over 24 months" were read again for birth to 48 months. So the posts about children under
2 years and those about children of 2 and 3 years were read under two briefs by different
readers, and a jump at 24 months may partly come from that. A count is a number of posts
tagged by one reader; in a test, three coders agreed on the main pattern for 21 of 30
shared posts, so small differences mean nothing. Most of the first reading's posts were
read without the poster's own later replies. Most writers do not say they are a mother:
write "parents". Reddit is not the market: its users are mostly American, younger and
English-speaking, and people post more when things are hard. Still unread: 97,521 posts of
the same subreddits, and all replies by people other than the poster. A few posts in the
counts are promotional, fictional or AI-assisted. Paying is counted from the readers'
`paid` column only.

## What to write

1. **`## Limits`**, in plain sentences and bullets a person can follow: where the posts
   come from, how they were chosen, how many, what a count is, then one bullet per thing
   this page cannot tell us or that weakens it (from "Background").
2. **`## What changes with the child's age`**: the most important part of the page. The
   owner's own observation: what parents write about changes with the child's age, so each
   age needs its own approach. First one finding that shows the whole picture: a table
   with the six ages as rows and the largest patterns as columns (shares), then in "What it
   looks like" the plain story: which worry leads at which age, and where it turns. Then
   one finding for each pattern whose share clearly changes with age (rises, falls, or
   peaks), each with its six-line list. Then one finding on what stays the same at every
   age. Quotes name the child's age.
3. **`## Who writes`**: what the writers say about who they are; where the posts come
   from. Two or three findings.
4. **`## Paying`**: how many posts name something paid for, by the child's age as a list;
   what kinds of thing are paid for (sort the rows in the numbers file into a few plain
   kinds, say that the sorting is yours, and name the rows that are not about the child);
   what is almost never paid for. Three or four findings.
5. **`## Next to the niche`**: the near posts. Why a post is near (the borders, as a list
   with plain names: for example "mainly about sleep", "the child's age is not stated",
   "the child is older than 48 months"); then the posts about children older than 48
   months, by age as a list, and what they are mainly about; say that these were counted
   but not read closely. Three or four findings.

Rules, besides those in FINDINGS-FORMAT.md:

- Always a pattern's full name. No shorthand.
- Every age with its unit, every time. Numbers across ages are a list or a table, one age
  per line; never a run of numbers in a sentence.
- "What it looks like": plain sentences as bullets. Concrete.
- "In their words": one to three quotes, whole sentences, the child's age before the quote
  where the finding compares ages.
- Closing line as the format says, in full sentences that say what is meant.
- No number that is not in the numbers file or counted by you from the tags in
  `posts.tsv`. No keyword scans.
- No word limit. Do not shorten sentences to save room.

## Your output

`baby-development/findings/2026-11/parts/cross.md`:

```
# baby-development: what hurts, and what do they want?

**Written:** 2026-11-22 from `evidence/2026-11/birth-to-48-months/` and the sections in `findings/2026-11/`.
**Reviewed by the owner:** not yet

## Limits
...
## What changes with the child's age
### <finding>
...
## Who writes
...
## Paying
...
## Next to the niche
...
```

## Check before you finish (must print OK)

Run from `~/GitHub/_research`:

```
python3 -I ~/GitHub/_home/.agents/skills/write-findings/check_findings.py baby-development/findings/2026-11/parts/cross.md --quotes baby-development/quotes
```

Then read your file once from top to bottom as the owner would, and fix every sentence a
person could not understand without having seen the evidence.

## Report back (short)

The checker's output line, the number of findings, and anything in the numbers that looked
wrong or contradictory.

# Brief: one pattern's findings, split by the child's age

You write the findings for **one pattern**, separately for three ages of the child. Your
prompt names the pattern number P (two digits: PP). Working directory: `~/GitHub/_research`.
Other writers write the other patterns at the same time. Write only the one file named
under "Your output". No network. Do not use git. Do not spawn other agents. Never modify
any other file.

## Why

The owner will have one avatar (a portrait of the buyer) written for each of three ages
of the child: birth to 3 months, 4 to 11 months, 12 to 18 months. The copy that follows
is shown to a parent who has already said how old the child is, so each avatar needs a
findings page that holds its own parents and nothing else. Earlier findings were cut at
"under 12 months" and "12 to 24 months"; counts per narrower age showed that what
parents write about turns at about 4 months, so the owner set these three ages on
2026-11-25. Children older than 18 months are not part of this work.

## Who reads it

**The owner, a person, who has not seen the evidence and reads this to decide what to do.**
Write so that every finding can be read alone and understood at once.

## Read first

1. `~/GitHub/_home/.agents/skills/write-findings/FINDINGS-FORMAT.md`: the form and its rules. Whole.
2. `~/GitHub/_research/README.md`: "Research never censors" and "Conventions".
3. `~/GitHub/_research/glossary.md`: the words to use.
4. `baby-development/_work/2026-11/findings-to-18-months/numbers-PP.md`: your numbers. Whole. Use them as they are.
5. `baby-development/findings/2026-11/parts-by-age/pattern-PP.md`, its groups "Under 12
   months" and "12 to 24 months": the same pattern as written two days ago for wider
   ages. Whole, with the Read tool. The owner read the 12 to 24 months page and found it
   clear; keep to its plainness. Its counts and its choice of quotes are for other ages:
   take neither over without checking against your numbers sheet and the post's stage.
6. Every digest form named in a row of your numbers sheet for any of the three
   ages. A row `second-reading/05.03` is the third `###` form in the
   "yes posts" part of `baby-development/evidence/2026-11/second-reading/digest-05.md`.
   Read the second-reading digests' "yes posts" and "across the yes posts" parts whole,
   with the Read tool, not through a script that shortens lines. For a row from
   `age-reread/`, read only that one form.

Open nothing in `findings/2026-10/`, `evidence/2026-10/`, `quotes/2026-10/`, `_work/2026-10/`.
Quote records are in `baby-development/quotes/reddit-sr*.jsonl` and `reddit-ar*.jsonl`
(each has `id`, `post_id`, `quote`); a quote may be any word-for-word part of the record
with that id. The child's age for a post is the `stage` column of
`baby-development/evidence/2026-11/birth-to-48-months/posts.tsv`.

## Background

The niche: the development of a child from birth to 48 months (up to the fourth birthday).
A random sample of 20,000 Reddit posts (twelve parenting subreddits, 1 April to 24 October
2026, no keyword) was read; 3,811 are on the niche, each with one main pattern. By the
child's age: 372 from birth to 3 months, 978 at 4 to 11 months, 577 at 12 to 18 months;
the 1,884 others are about older children or state no age and are left out here. Digest readers sorted each pattern's posts into forms;
every form lists its posts, so a script counted each form per age. Most writers do not say
they are a mother: write "parents", not "she" or "mothers". A count is a number of posts
tagged by one reader; small differences mean nothing.

Two things were not counted per age and must never be estimated: how many posts say what
other people told them, and how many say how the parent feels. For those you choose
quotes from the right age and describe them; you give no number of your own.

## What to write

Three groups, `## Birth to 3 months`, `## 4 to 11 months`, `## 12 to 18 months`. Every
finding's heading starts with its group's name and a colon.

### In each of the three groups, in this order

1. **The pattern at this age, as a whole.** This finding is copied to the age's main page
   and must stand alone there. Heading: `<age>: <one plain claim about this pattern at this
   age>`. `What "<pattern's full name>" covers` (one or two sentences). `How many:` the
   first line of the age in your numbers sheet (out of all on-niche posts of the age).
   `What it looks like:` the main page was too long last time, so here only: one bullet
   for each of your three largest findings under 2 below (what the parents describe or
   ask, then its number of posts), one bullet that names the rest in a sentence, one
   bullet on what they have already tried (with the count from the sheet) and on paying
   (the count from the sheet), and one bullet saying how this age differs from the other
   two, in words, without numbers of the other ages. Everything else is in your findings
   under 2 to 5, which go to the detail page.
   `In their words:` two or three quotes from this age. The closing line.
2. **The forms at this age.** Join rows of the sheet that say the same kind of thing and
   add their "Posts at this age"; 2 to 6 findings, fewer when the age has few posts,
   largest first; "smaller forms" comes after them and does not count toward the six.
   `How many: <N> of the <pattern's posts at this age> on-niche posts about this for a
   child of this age (<share>%)`. Every row of the age goes into exactly one finding.
   Rows too small to stand alone go into one last finding, `<age>: smaller forms`, whose
   "What it looks like" lists each as a bullet: the claim, then its posts at this age.
   The `How many` numbers of these findings sum to the pattern's posts at this age.
   A form's posts at the other ages are not yours here: describe only what the posts of
   this age say. Where the digest's summary of a form mixes ages, rely on the quotes from
   this age (last column of the sheet) and on the quote records of the same posts.
   With fewer than 10 posts at this age: one finding only, besides finding 1, listing
   each row as a bullet.
   With no post at this age: the group holds finding 1 only. Its heading says that no
   on-niche post about a child of this age is mainly about this pattern; its `How many`
   is `0 of the <on-niche posts of the age>`; "What it looks like" says in one bullet at
   which age the pattern begins; no quotes.
3. **What they already tried.** `How many:` from the sheet (the reader's column).
4. **What they paid for.** `How many:` from the sheet; say what kinds of thing, from the
   list. With none: skip this finding and say so in finding 1.
5. **What other people told them, and how they feel.** Not counted per age. Use this
   `How many` line, with the pattern's posts under 2 years and the two tag counts taken
   from the digests' tag tables (sum the second-reading digests of the pattern):
   `**How many:** <n> of the <N> on-niche posts about this in the reading of children
   under 24 months say what other people told them or did, and <m> say how the parent
   feels. These were not counted separately for this age.` (N is the pattern's posts in
   that reading; it holds a few posts with no age stated.) Then describe what the quotes
   from this age say. The sheet's last part lists the digests' quotes of this kind by
   age; you may also use any quote record of this pattern's posts of this age. Skip this
   finding only when you find no such quote from this age.

## Rules, besides those in FINDINGS-FORMAT.md

- **A quote under an age's heading comes from a post about a child of that age.** The
  checker tests this. A 10-month-old's first words on the "Birth to 3 months" page is the worst
  mistake this part can make.
- The three ages come from one reading, so a form's counts may be compared across them.
  Say nothing about children older than 18 months.
- Always the pattern's full name, and other patterns' full names. No shorthand.
- Every age with its unit, every time. Write ages plainly: "a baby of 7 months", not
  `baby_6_9_months`. Give the exact age when the quote record states it, otherwise the
  band ("12 to 18 months").
- Do not quote a post whose own words put the child outside the age it is tagged with,
  or a later reply that speaks about a later age.
- "What it looks like": plain sentences as bullets. Concrete: what the child does, what
  the parent asks. No abstractions.
- "In their words": two to four quotes, whole sentences, never fragments. Say the child's
  age before a quote where it helps. Choose quotes for what they say, never for or against
  their subject. Prefer the quotes with the most force: the sentence a parent would
  recognise as their own worst moment or their own exact question.
- Closing: "Do not read this as:" when the number is easy to read too much into; "Some
  say the opposite:" with a quote from the same age when posts contradict the finding;
  both when both hold; otherwise the fixed line. Full sentences that say what is meant.
- A post the digest marks as promotional, fictional, AI-assisted or second-hand keeps
  that label where you quote it.
- Finding 5's fixed line speaks of "children under 24 months" because that is what was
  counted; that is right, and it is the only place where older children are mentioned.
- Paying: count and name only the posts in your sheet (the reader's column). The digests'
  "bought" quotes partly come from other posts; do not add them to the count.
- In "smaller forms", rows that say the same kind of thing may share one bullet, with
  their posts added.
- You may use the `about`, `wants` and `already_did` columns of `posts.tsv` to find the
  posts of a form at an age. Read a quote record whole before you quote from it.
- A text posted in two subreddits is counted twice: say so where you notice it, and quote
  it once.
- No word limit. Do not shorten sentences to save room.
- State only what the digests and the quote records say.

## Your output

`baby-development/findings/2026-11/parts-to-18-months/pattern-PP.md`, in this layout:

```
# baby-development: <pattern's full name>, by the child's age

**Written:** 2026-11-25 from the digests in `evidence/2026-11/`.
**Reviewed by the owner:** not yet

## Limits

See the Limits of each age's page.

## Birth to 3 months

### Birth to 3 months: <finding>
...

## 4 to 11 months

### 4 to 11 months: <finding>
...

## 12 to 18 months

### 12 to 18 months: <finding>
...

## Coverage

<details>
<summary>Every form of the digests with posts at these ages, and where it went</summary>

| Row | Age | Posts | Went to |
|---|---|---|---|
| second-reading/05.03 | 4 to 11 months | 7 | 4 to 11 months: <the finding's heading, exactly> |

</details>
```

The Coverage table has one line for every row of your numbers sheet under each of the
three ages, with the row's "Posts at this
age". Build it by script and fill in the last column.

## Check before you finish (both must print OK)

Run from `~/GitHub/_research`:

```
python3 -I ~/GitHub/_home/.agents/skills/write-findings/check_findings.py baby-development/findings/2026-11/parts-to-18-months/pattern-PP.md --quotes baby-development/quotes
python3 -I _tools/verify_stage_part.py baby-development/findings/2026-11/parts-to-18-months/pattern-PP.md P baby-development/_work/2026-11/forms-to-18-months.tsv baby-development/evidence/2026-11/birth-to-48-months/posts.tsv baby-development/quotes @baby-development/_work/2026-11/age-groups-to-18-months.txt "Birth to 3 months" "4 to 11 months" "12 to 18 months"
```

If a checker rejects something that is right, do not work around it: say so in your
report. Then read your part once from top to bottom as the owner would, and fix every
sentence a person could not understand without having seen the digests.

## Report back (short)

The checkers' output lines, the number of findings per age, which rows you joined and
were unsure about, where a digest's form mixed ages so that you had to rely on the quotes,
and anything that looked wrong.

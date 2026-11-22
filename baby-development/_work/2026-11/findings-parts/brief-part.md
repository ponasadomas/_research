# Brief: one pattern's part of the findings page

You write the part of the findings page for **one pattern**. Your prompt names the pattern
number P (two digits: PP) and its posts under 2 years (U) and at 2 and 3 years (A).
Working directory: `~/GitHub/_research`. Other writers write the other patterns at the same
time. Write only the one file named under "Your output". No network. Do not use git. Do not
spawn other agents. Never modify any other file.

## Who reads it

**The owner, a person, who has not seen the evidence and reads this to decide what to do.**
An earlier version of this page was unreadable: ages without units ("gone by 3"), runs of
numbers in a sentence, shorthand names for patterns, and a "But:" line that did not say
what it was against. Write so that every finding can be read alone and understood at once.

## Read first

1. `~/GitHub/_home/.agents/skills/write-findings/FINDINGS-FORMAT.md`: the form and its rules. Whole.
2. `~/GitHub/_research/README.md`: "Research never censors" and "Conventions".
3. `~/GitHub/_research/glossary.md`: the words to use.
4. `baby-development/_work/2026-11/findings-parts/numbers-PP.md`: the numbers for your pattern. Use them as they are.
5. Your two sections, **each whole, with the Read tool, not through a script that shortens lines**:
   - `baby-development/findings/2026-11/patterns/pattern-PP.md` (children under 2 years)
   - `baby-development/findings/2026-11/patterns-2-3-years/pattern-PP.md` (children of 2 and 3 years)

Open nothing in `findings/2026-10/`, `evidence/2026-10/`, `quotes/2026-10/`, `_work/2026-10/`.
Quote records are in `baby-development/quotes/reddit-sr*.jsonl` and `reddit-ar*.jsonl`; a
quote may be any word-for-word part of the record with that id, so you can take a fuller
sentence than the section shows. Each record has a `stage`: the child's age.

## Background

The niche: the development of a child from birth to 48 months. A random sample of 20,000
Reddit posts (twelve parenting subreddits, 1 April to 24 October 2026, no keyword) was
read; 3,811 are on the niche, each with one main pattern. The posts were read in two
readings: first up to 24 months, then the posts about children of 2 and 3 years. The two
sections follow those two readings, so "under 2 years" holds a few posts with no stated
age and "at 2 and 3 years" a few about younger children. Most writers do not say they are
a mother: write "parents", not "she" or "mothers". A count is a number of posts tagged by
one reader; small differences mean nothing.

## What to write

One group for your pattern, with these findings in this order.

1. **The pattern as a whole.** Headline: one plain claim. Then `What "<pattern's name>"
   covers`, `How many` (out of the 3,811 on-niche posts), `By the child's age` (the six
   lines from your numbers file, copied), `What it looks like` (how it differs under 2
   years and at 2 and 3 years), `In their words` (one quote per age group, each naming the
   child's age), and the closing line.
2. **Forms under 2 years.** Headings start `Under 2 years: `. Join forms of the section
   that say the same kind of thing and add their counts; 3 to 6 findings. `How many: <N>
   of the <U> on-niche posts about this for a child under 2 years (<share>%)`. Every
   on-niche form of the section goes into exactly one of your findings, whole. Forms too
   small to stand alone go into one last finding, `Under 2 years: smaller forms`, whose
   "What it looks like" lists each as a bullet: the claim, then its number of posts. The
   `How many` numbers of the "Under 2 years" findings sum to U.
3. **Forms at 2 and 3 years.** The same, headings start `At 2 and 3 years: `, out of A.
   Never add a count across the two age groups into one finding.
4. **Four findings across both age groups**, headings start `Both ages: `: what they
   already tried; what other people told them or did; what they bought or paid for; how
   they say they feel. `How many` is out of the pattern's total. For tried, others and
   feeling, add the two sections' counts under "Across the on-niche posts" (match them by
   what they say; their order differs between sections). For bought or paid, use only the
   numbers file ("Paying, as recorded by the readers") and say what kinds of thing. Say in
   "What it looks like" where the two age groups differ.

Rules, besides those in FINDINGS-FORMAT.md:

- Always the pattern's full name, and other patterns' full names. No shorthand.
- Every age with its unit, every time. Numbers across ages are a list, one age per line.
- "What it looks like": two to five plain sentences as bullets. Concrete: what the child
  does, what the parent asks. No abstractions.
- "In their words": two to four quotes, whole sentences, never fragments. Say the child's
  age before a quote where it helps. Choose quotes for what they say, never for or against
  their subject.
- Closing: "Do not read this as:" when the number is easy to read too much into; "Some say
  the opposite:" with a quote when posts contradict the finding; both when both hold;
  otherwise the fixed line. Each in full sentences that say what is meant.
- A post the section marks as promotional, fictional, AI-assisted or second-hand keeps
  that label where you quote it.
- No word limit. Do not shorten sentences to save room.
- State only what the sections and records say.

## Your output

`baby-development/findings/2026-11/parts/pattern-PP.md`, in this layout:

```
# baby-development: <pattern's full name>

**Written:** 2026-11-22 from `findings/2026-11/patterns/pattern-PP.md` and `findings/2026-11/patterns-2-3-years/pattern-PP.md`.
**Reviewed by the owner:** not yet

## Limits

See the Limits of the whole page.

## <Pattern's full name>

### <finding>
...

## Coverage

<details>
<summary>Every heading of the two sections, and where it went</summary>

| Section | Heading | Went to |
|---|---|---|
| under 2 years | <heading text, exactly> | <your finding's headline> / section title / near posts: not in this part |

</details>
```

The Coverage table has a row for every `##` and `###` heading of both sections, the heading
text copied exactly; build it by script and fill in the last column.

## Check before you finish (all must print OK)

Run from `~/GitHub/_research`:

```
python3 -I ~/GitHub/_home/.agents/skills/write-findings/check_findings.py baby-development/findings/2026-11/parts/pattern-PP.md --quotes baby-development/quotes --evidence baby-development/findings/2026-11/patterns/pattern-PP.md --evidence baby-development/findings/2026-11/patterns-2-3-years/pattern-PP.md
python3 -I _tools/verify_part.py baby-development/findings/2026-11/parts/pattern-PP.md "Under 2 years=U" "At 2 and 3 years=A"
```

Then read your part once from top to bottom as the owner would, and fix every sentence a
person could not understand without having seen the sections.

## Report back (short)

The checkers' output lines, the number of findings, which forms you joined and were unsure
about, and anything in the sections that looked wrong.

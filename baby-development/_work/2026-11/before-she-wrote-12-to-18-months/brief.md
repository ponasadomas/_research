# Brief for a reader: what happened before she wrote

You are reader N (your number is in your task). You read about 144 Reddit posts (your count is in your task) by parents of
children of 12 to 18 months and note three things about each. Nothing else. You send no
other agents.

## Why

We want to know what brings these parents to the point of asking strangers for help:
what happened just before they wrote. We will count your notes. So a guess is worse
than "not stated": it puts a false number in the count.

## What you read

`~/GitHub/_research/baby-development/_work/2026-11/before-she-wrote-12-to-18-months/in/reader-N-part-01.txt`
to `reader-N-part-06.txt`. Read every post in full, every part. Each post starts with
`=== POST <id> ===`. Do not search the files for words; read them.

## What you write

One file: `~/GitHub/_research/baby-development/_work/2026-11/before-she-wrote-12-to-18-months/out/reader-N.tsv`

Tab-separated, one line per post, this first line exactly:

    post_id	before	before_quote	when_where	when_where_quote	asked	asked_quote

| Field | What goes in it |
|---|---|
| `post_id` | The id from the `=== POST` line |
| `before` | What happened that made the parent write now, in your own plain words, 3 to 12 words. Examples of the kind of thing, not a list to choose from: "doctor's visit today", "saw a friend's younger baby crawl", "mother-in-law's remark", "read an article", "child bit another child at daycare today". If the post tells of a long-standing worry and names no event that set off the writing, write `no event: ongoing worry`. If it is a plain question with no worry and no event (what toy to buy), write `no event: plain question` |
| `before_quote` | The sentence or part of a sentence from the post that shows it, copied word for word |
| `when_where` | When or where the parent is while writing, only if the post says so: "at 3am while feeding", "at work", "baby napping on me". 3 to 12 words |
| `when_where_quote` | The words from the post that show it, word for word |
| `asked` | Whom the parent already asked or told about this before posting, and what came of it, only if the post says so: "pediatrician said wait until 9 months", "husband thinks it is fine", "googled it, got scared". 3 to 15 words. If several, the main ones, separated by "; " |
| `asked_quote` | The words from the post that show it, word for word (for the first one named) |

Rules:

- Where the post does not say, write `not stated` in both the note and its quote. Most
  posts will have `not stated` in `when_where`. That is a true result. Do not infer the
  hour from tiredness, or an event from a worry.
- `no event: ...` in `before` still needs a quote: the sentence that best shows the
  worry or the question (the title will do).
- A quote is one unbroken stretch from the post, copied exactly, spelling mistakes
  included. No "..." inside it, no tab and no line break in it. Keep it under 40 words.
- No tab and no line break inside any field.
- Record what the post says, whatever the subject. Leave nothing out because it is
  ugly, odd or off the point.

## Your working files

The scratch folder is shared with the other readers, who run at the same time. Keep any
working file in a folder of your own, named `reader-N`, so that nobody overwrites yours.

## Check before you finish

Run, and repair your file until it prints `OK: <your count> posts`:

    cd ~/GitHub/_research && python3 -I _tools/before_she_wrote.py check baby-development/_work/2026-11/before-she-wrote-12-to-18-months/out/reader-N.tsv baby-development/_work/2026-11/before-she-wrote-12-to-18-months/in N

If a quote fails, copy it again from the post; never change a note to `not stated` only
to make the check pass.

## What you report back

Three lines: the check's last line; how many posts had an event in `before`; anything
that did not fit the fields. Do not commit anything.

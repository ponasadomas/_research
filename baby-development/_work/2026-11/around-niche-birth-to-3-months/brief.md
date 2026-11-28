# Brief for a reader: around the niche, a baby from birth to 3 months

You are reader N (your number and your count of posts are in your task). You read Reddit
posts by parents of a baby from birth to 3 months and note five things about each.
Nothing else. You send no other agents.

## Why

These posts are about a baby of this age but not mainly about the baby's development:
they are about the baby's sleep, feeding, or the parent's own state (exhaustion, mood,
coping, the partner, the family), or about equipment and getting around. We want to know
what exactly is hard for these parents and how they say it. Your notes will be sorted
into groups and counted, and the parents' sentences you copy will be used word for word.
So a guess is worse than "not stated", and a changed word in a quote is a fault.

## What you read

`~/GitHub/_research/baby-development/_work/2026-11/around-niche-birth-to-3-months/in/reader-N-part-01.txt`
to `reader-N-part-06.txt`. Read every post in full, every part. Each post starts with
`=== POST <id> ===`. Do not search the files for words; read them.

## What you write

One file: `~/GitHub/_research/baby-development/_work/2026-11/around-niche-birth-to-3-months/out/reader-N.tsv`

Tab-separated, one line per post, this first line exactly:

    post_id	hard	hard_quote	feels_quote	wants	wants_quote	tried

| Field | What goes in it |
|---|---|
| `post_id` | The id from the `=== POST` line |
| `hard` | What exactly is hard, or what the post is about, in your own plain words, 5 to 15 words, concrete. Not "sleep problems" but "baby sleeps only when held, parent cannot sleep at all". Not "feeling overwhelmed" but "alone all day since husband returned to work, dreads mornings". If the post is happy or neutral, say what it is: "shares joy at first night of five hours' sleep" |
| `hard_quote` | The sentence from the post that best shows it, in the parent's words, copied word for word. Choose the rawest, most telling one, not the most polite |
| `feels_quote` | A sentence or part of one in which the parent says how they themselves feel (tired, guilty, angry, scared, alone, happy), copied word for word. If the post has none, `not stated` |
| `wants` | What the parent says they want or asks for, 3 to 12 words, only as the post states it: "asks whether to switch formula", "wants to hear it gets better", "wants husband to help at night". Do not turn a problem round into a wish. If the post states none, `not stated` |
| `wants_quote` | The words from the post that show it, word for word; `not stated` if `wants` is |
| `tried` | What the parent says they already did about it, 3 to 15 words; `not stated` if the post names nothing |

Rules:

- `hard` and `hard_quote` are never `not stated`: every post is about something.
- A quote is one unbroken stretch from the post, copied exactly, spelling mistakes,
  swearing and emoji included. No "..." inside it, no tab and no line break in it. Keep
  it under 45 words. It may be the title.
- No tab and no line break inside any field.
- Record what the post says, whatever the subject. Leave nothing out and soften nothing
  because it is ugly, dark, angry or off the point. A parent who writes that they regret
  the baby or want to leave is recorded in exactly those words.
- The same parent's feeling may be the same sentence as `hard_quote`; that is allowed.

## Your working files

The scratch folder is shared with the other readers, who run at the same time. Keep any
working file in a folder of your own, named `reader-N`, so that nobody overwrites yours.

## Check before you finish

Run, and repair your file until it prints `OK: <your count> posts`:

    cd ~/GitHub/_research && python3 -I _tools/around_niche.py check baby-development/_work/2026-11/around-niche-birth-to-3-months/out/reader-N.tsv baby-development/_work/2026-11/around-niche-birth-to-3-months/in N

If a quote fails, copy it again from the post; never change a field to `not stated` only
to make the check pass.

## What you report back

Three lines: the check's last line; how many posts had a `feels_quote`; anything that did
not fit the fields. Do not commit anything.

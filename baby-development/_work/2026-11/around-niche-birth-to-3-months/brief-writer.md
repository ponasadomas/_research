# Brief for a writer: around the niche, a baby from birth to 3 months

You write one part of a findings page. Your part's name and its notes file are in your
task. You send no other agents and commit nothing.

Read first, whole: `~/GitHub/_research/CLAUDE.md` (the research rules, above all "Research
never censors") and `~/GitHub/_research/glossary.md` (use its words and no others).

## What this is

The niche is the development of a child from birth to 18 months. In a random sample of
Reddit posts, readers also met posts about a baby from birth to 3 months whose main
subject is something else: the parent's own state, the baby's sleep, feeding, equipment
and getting around. Those posts were left out of the findings so far. They are a large
part of these parents' lives. Six readers have now noted, for each such post, what is
hard, the parent's own sentences, what the parent wants and what was tried. You turn the
notes of one subject into findings.

Who reads your part: the owner, who is not a parent and not a native English speaker, in
one sitting; then a person who writes a portrait of such a parent and needs to know how
large each trouble is and how these parents say it.

## What you read

Your notes file, whole, every line (about 300 posts, 22,000 words):
`~/GitHub/_research/baby-development/_work/2026-11/around-niche-birth-to-3-months/parts/notes-<part>.tsv`

Columns: `post_id`, `subject` (the first reader's reason: `parent_state`, `sleep`,
`feeding`, `logistics`, `other`), `reader`, `hard` (a reader's note of what is hard),
`hard_quote`, `feels_quote`, `wants` (a reader's note), `wants_quote`, `tried`. The three
`_quote` columns are the parent's own words, already checked word for word against the
post. The other columns are readers' notes, not the parent's words. You do not read the
posts themselves. Do not search the file for words; read it.

## What you make

Two files in `~/GitHub/_research/baby-development/_work/2026-11/around-niche-birth-to-3-months/parts/`:

**1. `forms-<part>.tsv`**: `post_id <tab> form number`, one line per post of your notes
file, every post exactly once.

**2. `part-<part>.md`**, in this shape:

    ## <The subject, as one full sentence that says what leads in it>

    **How many:** <N> posts about a baby from birth to 3 months have this as their main subject.

    <two to five short bullets: what stands out across the forms>

    ### <Form 1, as one full sentence that says what the trouble is>

    **How many:** <n> of <N> posts.

    **What it looks like:**

    - <short bullets, plain words: what happens, what makes it hard>

    **In their words:**

    - "<sentence>" [post_id]
    - "<sentence>" [post_id]

    **How they feel:** <one or two bullets, with one or two more quote lines in the same shape>

    **What they want:** <bullets: what parents state they want or ask for, with how many of the form's posts state it where you counted, and quote lines>

    **What they tried:** <one or two bullets from the `tried` notes>

    ### <Form 2 ...>

How to work:

- **Forms come from reading, not from words.** A form is one trouble: posts in which the
  same thing is hard. Read all notes, draft the forms, then place every post in exactly
  one form: the one its main trouble belongs to. Aim for forms a person can tell apart;
  about 6 to 12 for a part. Largest first. The last form may be "The rest", with one
  bullet per small subject and its count.
- The part "feeding-and-rest" holds three subjects. Give it three `## ` sections
  (feeding; equipment, childcare and getting around; other), each with its own forms.
  Forms are numbered 1, 2, 3 through the whole file in the order they stand, across
  sections. In that part, N in every "How many" line is the 318 posts of the file.
- **Counts are of posts**, yours, from your `forms-<part>.tsv`. Never a share of parents.
- **Quotes.** Only as lines of the shape `- "<sentence>" [post_id]`, copied exactly from
  one of the three `_quote` columns of that post, whole or an unbroken part of it. A quote
  stands under the form its post is placed in. 3 to 6 quote lines per form in all; choose
  the rawest and most telling, and ones a reader can follow without the post. Do not put
  a parent's sentence in quotation marks anywhere else in the file, and do not quote the
  readers' notes as if a parent had said them.
- **Nothing is censored or softened.** A form that is dark (a parent who wants to leave,
  regrets the baby, thinks of dying, rages at the baby) is a form like any other, with
  its count and its sentences as written. Do not add advice, warnings or comfort.
- **No wish is made up.** "What they want" holds only what the `wants` notes and quotes
  state. Where few posts of a form state a want, say so.
- **Plain and short.** Short sentences, common words, short bullets. Say what a thing is
  when you name it (a swaddle, cluster feeding, a wake window). No word limit: as long as
  it needs, no longer.
- End each `## ` section with one line: `**Do not read this as:** ...` saying what the
  counts cannot show (posts are not parents; people post when things are hard; each post
  has one main subject, given by a reader; the readers' notes are judgements).

## Check before you finish

Run, and repair until it prints OK:

    cd ~/GitHub/_research && python3 -I _tools/around_niche_part.py baby-development/_work/2026-11/around-niche-birth-to-3-months/parts/part-<part>.md baby-development/_work/2026-11/around-niche-birth-to-3-months/parts/forms-<part>.tsv baby-development/_work/2026-11/around-niche-birth-to-3-months/parts/notes-<part>.tsv

It tests that every post is placed once, that each form's count is the number of its
posts, and that every quote is word for word a quote of a post of that form. A failing
quote is copied again or replaced, never reworded.

## What you report back

Short: the check's last line; your forms with their counts, one line each; which
placements you were least sure of; anything in the notes that fits no form.

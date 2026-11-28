#!/usr/bin/env python3
"""Join the three checked parts of an "around the niche" page into a short main page and three pages in full.

  around_niche_join.py <parts folder> <findings folder> <slug, e.g. 12-to-18-months> "<age in words>" <on niche> <all posts of the age> "<how made>"
"""
import os, re, sys

W, F, slug, age, on, total, made = sys.argv[1:8]
D = os.path.join(F, "around-the-niche-by-age", slug); os.makedirs(D, exist_ok=True)
names = [("own-state", "01-the-parents-own-state.md"), ("sleep", "02-sleep.md"), ("feeding-and-rest", "03-feeding-equipment-and-other.md")]
secs = []
for part, fn in names:
    t = open(os.path.join(W, f"part-{part}.md")).read()
    open(os.path.join(D, fn), "w").write(f"# baby-development: around the niche, {age}, in full\n\nOne of three pages behind `../../around-the-niche-{slug}.md`. **Reviewed by the owner:** not read; checked by script only.\n\n" + t)
    for sec in re.split(r"^## ", t, flags=re.M)[1:]:
        head = sec.split("\n")[0].strip()
        intro = re.sub(r"\n\*\*Do not read this as:\*\*.*", "", sec.split("\n### ")[0].split("\n", 1)[1].strip(), flags=re.S)
        rows = []
        for b in re.split(r"^### ", sec, flags=re.M)[1:]:
            n = re.search(r"\*\*How many:\*\* (\d+) of", b).group(1)
            q = re.search(r'^- (".+" \[[a-z0-9]+\])\s*$', b, re.M)
            rows.append(f"| {b.split(chr(10))[0].strip()} | {n} | {q.group(1).replace('|', '/') if q else ''} |")
        dn = re.search(r"^\*\*Do not read this as:\*\*.*$", sec, re.M)
        secs.append(f"\n## {head}\n\n{intro}\n\n| The trouble | Posts | In their words |\n|---|---|---|\n" + "\n".join(rows) + "\n\n" + (dn.group(0) if dn else "") + f"\n\n**In full:** `around-the-niche-by-age/{slug}/{fn}`")
near = int(total) - int(on)
head = f"""# baby-development: around the niche. {age[0].upper() + age[1:]}

**Written:** from readers' notes on the {near} posts about {age} that are near the niche, not on it.
**Reviewed by the owner:** not read; checked by script only.

## Limits

- **What this is.** The niche is the child's development. In the random sample of 20,000 posts, {int(total):,} are about {age}. {on} of them are on the niche and are in `what-hurts-{slug}.md`. The other {near} are mainly about something else: the parent's own state, sleep, feeding, equipment and getting around. This page is about those {near}. They are not her centre. They are a large part of her life.
- **How it was made.** {made}
- **What the counts are.** Posts, not parents. Each post has one main subject, given by a reader, and one form, given by a writer; many posts carry several troubles at once, and the forms inside a subject overlap. People post when things are hard.
- **Known faults.** Some posts are in the sample twice and are counted twice; some are about an older child or are not written by a parent (the pages in full name them). Counts inside a form were made by the writers by hand and not tested.
- **Ids.** A sentence is followed by the id of its post.
- **In full:** `around-the-niche-by-age/{slug}/` (three pages).
"""
open(os.path.join(F, f"around-the-niche-{slug}.md"), "w").write(head + "\n".join(secs) + "\n")
print("written", os.path.join(F, f"around-the-niche-{slug}.md"))

#!/usr/bin/env python3
"""Check one writer's part of an "around the niche" findings page.

  around_niche_part.py <part.md> <forms.tsv> <notes part tsv>

forms.tsv: post_id <tab> form number, one line per post of the notes file, each once.
part.md: forms are the "### " headings, numbered 1, 2, 3 in the order they stand. Under
each: "**How many:** n of N posts", and quotes as lines `- "<sentence>" [post_id]`.
Tests: every post placed once; each form's n equals its posts in forms.tsv; N is the
number of posts in the notes file; every quote is word for word a quote of that post in
the notes, and that post is in the form the quote stands under.
"""
import csv, re, sys

csv.field_size_limit(10**9)
md, forms, notes = sys.argv[1:4]


def norm(s):
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"')): s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip().lower()


N = {r["post_id"]: norm(" || ".join((r["hard_quote"], r["feels_quote"], r["wants_quote"]))) for r in csv.DictReader(open(notes), delimiter="\t", quoting=csv.QUOTE_NONE)}
problems, place = [], {}
for ln, line in enumerate(open(forms).read().split("\n"), 1):
    if not line.strip() or line.startswith("post_id"): continue
    c = line.split("\t")
    if len(c) != 2 or not c[1].strip().isdigit(): problems.append(f"forms line {ln}: need post_id <tab> form number"); continue
    if c[0] not in N: problems.append(f"forms line {ln}: {c[0]} is not one of your posts"); continue
    if c[0] in place: problems.append(f"forms line {ln}: {c[0]} is placed twice")
    place[c[0]] = int(c[1])
for i in sorted(set(N) - set(place)): problems.append("not placed in any form: " + i)
text = open(md).read()
blocks = re.split(r"^### ", text, flags=re.M)[1:]
if not blocks: problems.append('no form: forms are "### " headings')
for k, b in enumerate(blocks, 1):
    head = b.split("\n")[0].strip()
    have = sum(1 for v in place.values() if v == k)
    m = re.search(r"^\*\*How many:\*\* (\d+) of (\d+) posts", b, re.M)
    if not m: problems.append(f'form {k} "{head[:50]}": no line "**How many:** n of N posts"')
    else:
        if int(m.group(1)) != have: problems.append(f'form {k} "{head[:50]}": says {m.group(1)} posts, forms.tsv has {have}')
        if int(m.group(2)) != len(N): problems.append(f'form {k}: N must be {len(N)}, the posts of your notes file')
    qs = re.findall(r'^- "(.+)" \[([a-z0-9]+)\]\s*$', b, re.M)
    if not qs: problems.append(f'form {k} "{head[:50]}": no quote line `- "<sentence>" [post_id]`')
    for q, i in qs:
        if i not in N: problems.append(f"form {k}: [{i}] is not one of your posts")
        elif norm(q) not in N[i]: problems.append(f'form {k}: not word for word in the notes of {i}: "{q[:60]}"')
        elif place.get(i) != k: problems.append(f"form {k}: quote from {i}, which forms.tsv places in form {place.get(i)}")
for v in sorted(set(place.values())):
    if v < 1 or v > len(blocks): problems.append(f"forms.tsv uses form {v}, the page has {len(blocks)} forms")
for bad in re.findall(r'"[^"\n]{15,}"(?! \[[a-z0-9]+\])', re.sub(r'^- ".+" \[[a-z0-9]+\]\s*$', "", text, flags=re.M)):
    problems.append(f"a quoted sentence outside a quote line, or without its [post_id]: {bad[:60]}")
if problems:
    print("\n".join(problems[:60])); sys.exit(f"{len(problems)} problems")
print(f"OK: {len(N)} posts in {len(blocks)} forms, {len(re.findall(chr(94) + r'- .+ \[[a-z0-9]+\]\s*$', text, re.M))} quotes")

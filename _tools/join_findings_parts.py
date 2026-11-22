#!/usr/bin/env python3
"""Make a findings page and its detail pages from parts written by several writers.
  python3 -I _tools/join_findings_parts.py <parts dir> <patterns.tsv> <main page.md> <detail folder>
  (run from ~/GitHub/_research)
<parts dir> holds cross.md (Limits and the groups that cut across the patterns) and
pattern-NN.md (one pattern in full, with its own Coverage table). patterns.tsv has the
columns pattern, name, all, ...
The main page is cross.md with one group added after its first two groups: the first
finding of every pattern (the pattern as a whole), largest pattern first, pattern 0 last,
each with a pointer to its detail page. A detail page is the part as written, named
NN-<pattern's name>.md in the detail folder, its Limits pointing to the main page."""
import os, re, sys
parts, tsv, main, detail = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3], sys.argv[4].rstrip("/")
os.makedirs(detail, exist_ok=True)
def groups(text):
    p = re.split(r"^## (.*)$", text, flags=re.M)
    return p[0], [(p[i].strip(), p[i + 1].strip("\n")) for i in range(1, len(p) - 1, 2)]
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]
rows = [l.split("\t") for l in open(tsv).read().split("\n")[1:] if l.strip()]
order = sorted(rows, key=lambda r: (r[0] == "0", -int(r[2])))
head, cross = groups(open(f"{parts}/cross.md", encoding="utf-8").read())
summary = []
for k, r in enumerate(order, 1):
    text = open(f"{parts}/pattern-{int(r[0]):02d}.md", encoding="utf-8").read()
    _, gs = groups(text); group = next(b for n, b in gs if n not in ("Limits", "Coverage"))
    gname = next(n for n, b in gs if n not in ("Limits", "Coverage"))
    first = "### " + re.split(r"^### ", group, flags=re.M)[1].rstrip()
    fname = f"{k:02d}-{slug(gname)}.md"
    summary += [first, "", f"**In full:** `{os.path.relpath(detail, os.path.dirname(main))}/{fname}`: what this looks like under 2 years, at 2 and 3 years, and what these parents tried, were told, paid for and feel.", ""]
    text = re.sub(r"(^## Limits\n\n).*?(?=^## )", lambda m: m.group(1) + f"See \"Limits\" in `{os.path.relpath(main, detail)}`, the main page. This page holds one pattern in full.\n\n", text, count=1, flags=re.M | re.S)
    open(f"{detail}/{fname}", "w", encoding="utf-8").write(text)
page = [head.strip(), ""]
for i, (name, body) in enumerate(cross):
    page += [f"## {name}", "", body, ""]
    if i == 1:
        page += ["## The thirteen patterns, one finding each", "", "Largest first. Each pattern has a page of its own with all its findings.", ""] + summary
open(main, "w", encoding="utf-8").write("\n".join(page) + "\n")
print(f"main page {main}: {len(cross)} groups from cross.md and {len(order)} pattern findings; {len(order)} detail pages in {detail}/")

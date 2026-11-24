#!/usr/bin/env python3
"""Make one findings page per group of stages, and its detail pages, from parts.
  python3 -I _tools/join_stage_parts.py <parts dir> <older parts dir> <patterns.tsv> <findings dir> <detail folder name> "<last group's label in the older parts>" "<group>" ...
  (run from ~/GitHub/_research)
<parts dir> holds opening.md (Limits, then one group per stage group) and pattern-NN.md
(one group per stage group; the first finding of a group is the pattern as a whole at
that stage). Every finding's heading starts "<group>: ".
Main page per group, <findings dir>/what-hurts-<group>.md: the opening's Limits, the
opening's findings of the group, then the first finding of every pattern for the group,
largest first, "None of these" last, each pointing to its detail page.
Detail page, <findings dir>/<detail folder>/<group>/NN-<pattern>.md: all findings of the
pattern for the group. For the last group, whose detail was written earlier, the detail
page is its first finding followed by the findings of <older parts dir>/pattern-NN.md
whose heading starts with the given label or with "Both ages".
On the pages the "<group>: " at the start of a heading is dropped."""
import os, re, sys
parts, old, tsv, fdir, dname, oldlabel = sys.argv[1:7]; G = sys.argv[7:]
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]
def groups(text):
    p = re.split(r"^## (.*)$", text, flags=re.M)
    return p[0], {p[i].strip(): p[i + 1].strip("\n") for i in range(1, len(p) - 1, 2)}
def findings(body): return ["### " + f.rstrip() for f in re.split(r"^### ", body, flags=re.M)[1:]]
def strip(f, g):
    f = re.sub(r"^### " + re.escape(g) + r": (.)", lambda m: "### " + m.group(1).upper(), f, count=1)
    return f
def how(f):
    m = re.search(r"^\*\*How many:\*\* (\d[\d,]*) of", f, re.M); return int(m.group(1).replace(",", "")) if m else 0
names = {r[0]: r[1] for r in (l.split("\t") for l in open(tsv).read().split("\n")[1:] if l.strip())}
if "0" in names: names["0"] = "On-niche posts that fit none of the named patterns"
ohead, og = groups(open(f"{parts}/opening.md", encoding="utf-8").read())
written = re.search(r"^\*\*Written:\*\* (\S+)", ohead, re.M).group(1)
P = {p: groups(open(f"{parts}/pattern-{int(p):02d}.md", encoding="utf-8").read())[1] for p in names}
for g in G:
    gs = slug(g); ddir = f"{fdir}/{dname}/{gs}"; os.makedirs(ddir, exist_ok=True)
    main = f"{fdir}/what-hurts-{gs}.md"
    firsts = {p: findings(P[p][g])[0] for p in names}
    kept = "**Reviewed by the owner:** not yet"          # a review line already on the page is kept
    if os.path.exists(main):
        m = re.search(r"^\*\*Reviewed by the owner:\*\*.*$", open(main, encoding="utf-8").read(), re.M)
        if m: kept = m.group(0) + ("" if "not yet" in m.group(0) or "joined again" in m.group(0) else " (joined again since; check that nothing changed)")
    order = sorted(names, key=lambda p: (p == "0", -how(firsts[p])))
    page = [f"# baby-development: what hurts, and what do they want? A child {g[0].lower() + g[1:]}", "",
            f"**Written:** {written} from the digests in `evidence/2026-11/`. One of {len(G)} pages, one per age of the child: " + "; ".join(f"`what-hurts-{slug(x)}.md`" for x in G) + ". The page for the whole range is `what-hurts-and-what-she-wants.md`.",
            kept, "", "## Limits", "", og["Limits"], "",
            f"## What parents of a child {g[0].lower() + g[1:]} write about", ""]
    for f in findings(og[g]): page += [strip(f, g), ""]
    page += [f"## The {len(names)} patterns at this age, one finding each", "", "Largest first. Each pattern has a page of its own for this age, with all its findings.", ""]
    for k, p in enumerate(order, 1):
        fname = f"{k:02d}-{slug(names[p])}.md"
        page += [strip(firsts[p], g), "", f"**In full:** `{dname}/{gs}/{fname}`", ""]
        d = [f"# baby-development: {names[p]}. A child {g[0].lower() + g[1:]}", "", f"**Written:** {written}. A detail page of `../../what-hurts-{gs}.md`.", "**Reviewed by the owner:** not yet", "",
             "## Limits", "", f"See \"Limits\" in `../../what-hurts-{gs}.md`, the main page for this age. This page holds one pattern at one age in full.", "", f"## {names[p]}", ""]
        mine = findings(P[p][g])
        for f in mine: d += [strip(f, g), ""]
        if g == G[-1] and len(mine) == 1:
            o = groups(open(f"{old}/pattern-{int(p):02d}.md", encoding="utf-8").read())[1]
            body = next(b for n, b in o.items() if n not in ("Limits", "Coverage"))
            keep = [f for f in findings(body) if f.startswith(f"### {oldlabel}:") or f.startswith("### Both ages:")]
            d += [f"## The findings behind it, as written for the page for the whole range", "",
                  f"\"{oldlabel}\" is this age. A finding that starts \"Both ages\" counts the pattern's posts at every age from birth to 48 months, not only this one.", ""]
            for f in keep: d += [f, ""]
        open(f"{ddir}/{fname}", "w", encoding="utf-8").write("\n".join(d).rstrip() + "\n")
    open(main, "w", encoding="utf-8").write("\n".join(page).rstrip() + "\n")
    print(f"{main}: {len(findings(og[g]))} opening findings, {len(order)} pattern findings, words {len(' '.join(page).split()):,}; detail pages in {ddir}/")

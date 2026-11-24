#!/usr/bin/env python3
"""Count every form of the digests per group of stages, from the posts each form lists.
  python3 -I count_forms_by_stage.py <posts.tsv> <out.tsv> "<label>=<stage>|<stage>..." ... -- <digest.md> ...
The groups may also be given as @<file>, one group per line.
Each form gets a row id: <reading folder>/<digest number>.<its place in the digest>.
Reads only the "yes posts" part of each digest. A form's posts are its "Posts:" line; each
post's stage comes from posts.tsv. Posts whose stage is in no group are counted as "other".
No post is read again. Prints, per pattern, the on-niche posts in each group and how many
forms could be counted."""
import csv, re, sys
a = sys.argv[1:]; cut = a.index("--")
posts_f, out_f, groups, digests = a[0], a[1], a[2:cut], a[cut + 1:]
groups = [l.strip() for g in groups for l in (open(g[1:], encoding="utf-8") if g.startswith("@") else [g]) if l.strip()]
G = []; of = {}
for g in groups:
    lab, st = g.split("=", 1); G.append(lab)
    for s in st.split("|"): of[s.strip()] = lab
stage = {r["post_id"]: r["stage"] for r in csv.DictReader(open(posts_f, encoding="utf-8"), delimiter="\t")}
rows = []; nolist = 0; unknown = 0
for d in sorted(digests):
    t = open(d, encoding="utf-8").read()
    for part in re.split(r"^## ", t, flags=re.M)[1:]:
        head = part.split("\n", 1)[0]
        m = re.match(r"Pattern (\d+), share \d+: yes posts", head)
        if not m: continue
        for k, f in enumerate(re.split(r"^### ", part, flags=re.M)[1:], 1):
            claim = f.split("\n", 1)[0].strip()
            n = re.search(r"^(\d+) of (\d+) posts", f, re.M)
            p = re.search(r"^Posts: (.+)$", f, re.M)
            if not p: nolist += 1; continue
            ids = p.group(1).split(); c = dict.fromkeys(G + ["other"], 0)
            for i in ids:
                if i not in stage: unknown += 1
                c[of.get(stage.get(i, ""), "other")] += 1
            rows.append([d.split("/")[-2] + "/" + re.search(r"(\d+)\.md$", d).group(1) + f".{k:02d}", int(m.group(1)), claim, n.group(1) if n else "", len(ids)] + [c[g] for g in G + ["other"]])
with open(out_f, "w", encoding="utf-8", newline="") as o:
    w = csv.writer(o, delimiter="\t"); w.writerow(["row", "pattern", "form", "stated", "listed"] + G + ["other"]); w.writerows(rows)
print(f"forms counted {len(rows)}, forms without a Posts line {nolist}, listed posts not in posts.tsv {unknown}, stated != listed {sum(1 for r in rows if str(r[4]) != r[3])}")

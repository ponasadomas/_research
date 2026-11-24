#!/usr/bin/env python3
"""Check one pattern's part of findings written per group of stages.
  python3 -I _tools/verify_stage_part.py <part.md> <pattern> <forms.tsv> <posts.tsv> <quotes dir> @<groups file> "<split group>" ...
<forms.tsv> is the output of count_forms_by_stage.py with the same groups file. A finding
belongs to the group its heading starts with ("<group>: ...").
For every split group: the Coverage table (Row | Age | Posts | Went to) holds every form
of the pattern with posts in that group, once, with the right number; each "Went to" is a
finding's heading in that group; each such finding's "How many" equals the sum of its
rows, out of the pattern's posts in the group; the first finding of the group is out of
all on-niche posts of the group.
For every group: each quote in a finding of the group comes from a post whose stage is in
the group."""
import csv, glob, json, re, sys
part, pat, forms_f, posts_f, qdir, gfile = sys.argv[1:7]; split = sys.argv[7:]
of = {}; G = []
for l in open(gfile[1:], encoding="utf-8"):
    if l.strip():
        lab, st = l.strip().split("=", 1); G.append(lab)
        for s in st.split("|"): of[s] = lab
posts = [r for r in csv.DictReader(open(posts_f, encoding="utf-8"), delimiter="\t") if r["mark"] == "yes"]
grp = {r["post_id"]: of.get(r["stage"], "other") for r in posts}; stage = {r["post_id"]: r["stage"] for r in posts}
qpost = {}
for f in glob.glob(qdir.rstrip("/") + "/*.jsonl"):
    for l in open(f, encoding="utf-8"):
        if l.strip(): j = json.loads(l); qpost[j["id"]] = j["post_id"]
forms = [r for r in csv.DictReader(open(forms_f, encoding="utf-8"), delimiter="\t") if r["pattern"] == str(int(pat))]
t = open(part, encoding="utf-8").read(); problems = []
body, _, cov = t.partition("\n## Coverage")
blocks = [(b.split("\n")[0].strip(), b) for b in re.split(r"^### ", body, flags=re.M)[1:]]
heads = [n for n, _ in blocks]
if len(set(heads)) != len(heads): problems.append("two findings have the same heading")
def how(b):
    m = re.search(r"^\*\*How many:\*\* (\d[\d,]*) of (?:the )?(\d[\d,]*) ", b, re.M)
    return tuple(int(x.replace(",", "")) for x in m.groups()) if m else None
for n, b in blocks:
    g = next((x for x in G if n.startswith(x + ":")), None)
    if not g: problems.append(f'"{n[:60]}": heading does not start with a group name'); continue
    for i in dict.fromkeys(re.findall(r"\[([a-z]{2,}[0-9]{1,3}-[0-9]{3,5})\]", b)):
        pg = grp.get(qpost.get(i, ""))
        if pg != g: problems.append(f'"{n[:50]}": quote {i} is from a post at stage "{stage.get(qpost.get(i, ""), "not on-niche")}", not {g}')
cv = {}
for l in cov.split("\n"):
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) >= 4 and re.match(r"[\w-]+/\d+\.\d+$", c[0]):
        if (c[0], c[1]) in cv: problems.append(f"Coverage: {c[0]} / {c[1]} twice")
        cv[(c[0], c[1])] = (c[2], "|".join(c[3:]).strip())
for g in split:
    mine = [r for r in forms if int(r[g]) > 0]; total = sum(int(r[g]) for r in mine); sums = {}
    gtot = sum(1 for p in grp.values() if p == g)
    for r in mine:
        x = cv.get((r["row"], g))
        if not x: problems.append(f"Coverage: no line for {r['row']} / {g}"); continue
        if x[0] != r[g]: problems.append(f"Coverage: {r['row']} / {g} has {x[0]} posts, the table says {r[g]}")
        if x[1] not in heads or not x[1].startswith(g + ":"): problems.append(f'Coverage: {r["row"]} / {g} went to "{x[1][:60]}", which is not a finding of {g}'); continue
        sums[x[1]] = sums.get(x[1], 0) + int(r[g])
    for k in cv:
        if k[1] == g and k[0] not in [r["row"] for r in mine]: problems.append(f"Coverage: {k[0]} has no posts in {g}")
    gb = [(n, b) for n, b in blocks if n.startswith(g + ":")]
    if not gb: problems.append(f'no finding starts with "{g}:"'); continue
    h = how(gb[0][1])
    if h != (total, gtot): problems.append(f'"{gb[0][0][:60]}": the first finding of {g} must be {total} of {gtot:,}, not {h}')
    for n, b in gb[1:]:
        if n in sums:
            if how(b) != (sums[n], total): problems.append(f'"{n[:60]}": How many is {how(b)}, its rows give {sums[n]} of {total}')
    if sum(sums.values()) != total: problems.append(f"{g}: the findings' rows sum to {sum(sums.values())}, not {total}")
problems = list(dict.fromkeys(problems))
print(f"{part.split('/')[-1]}: findings {len(blocks)}, coverage lines {len(cv)}; " + ("OK" if not problems else "FAIL")); [print("  " + p) for p in problems[:30]]
sys.exit(1 if problems else 0)

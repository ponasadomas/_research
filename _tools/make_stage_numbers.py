#!/usr/bin/env python3
"""Make one numbers sheet per pattern for findings written per group of stages.
  python3 -I _tools/make_stage_numbers.py <niche> <round> <posts.tsv> <forms.tsv> <patterns.tsv> @<groups file> <out dir>
  (run from ~/GitHub/_research)
<forms.tsv> is the output of count_forms_by_stage.py with the same groups. Each sheet
holds, per group: the pattern's posts out of all on-niche posts of the group, how many
name something already tried and something paid for (the readers' columns), every form
of the digests with its posts in that group and the ids of its quotes from that group,
and the ids of the quotes in the digests' "across the yes posts" parts from that group.
A quote's group is the stage of its post in posts.tsv. Nothing is read again."""
import csv, glob, json, os, re, sys
niche, rnd, posts_f, forms_f, pat_f, gfile, out = sys.argv[1:8]
G = []; of = {}
for l in open(gfile[1:], encoding="utf-8"):
    if l.strip():
        lab, st = l.strip().split("=", 1); G.append(lab)
        for s in st.split("|"): of[s] = lab
posts = [r for r in csv.DictReader(open(posts_f, encoding="utf-8"), delimiter="\t") if r["mark"] == "yes"]
grp = {r["post_id"]: of.get(r["stage"], "other") for r in posts}
stage = {r["post_id"]: r["stage"] for r in posts}
qpost = {}
for f in glob.glob(f"{niche}/quotes/*.jsonl"):
    for l in open(f, encoding="utf-8"):
        if l.strip(): j = json.loads(l); qpost[j["id"]] = j["post_id"]
qgrp = lambda i: grp.get(qpost.get(i, ""), "other")
forms = list(csv.DictReader(open(forms_f, encoding="utf-8"), delimiter="\t"))
names = {r[0]: r[1] for r in (l.split("\t") for l in open(pat_f).read().split("\n")[1:] if l.strip())}
tot = {g: sum(1 for r in posts if grp[r["post_id"]] == g) for g in G + ["other"]}
ID = r"\[([a-z]{2,}[0-9]{1,3}-[0-9]{3,5})\]"
def digest_parts(row):                      # the text of one form, by its row id
    reading, rest = row.split("/"); nn, k = rest.split(".")
    f = f"{niche}/evidence/{rnd}/{reading}/digest-{nn}.md"; t = open(f, encoding="utf-8").read()
    part = next(p for p in re.split(r"^## ", t, flags=re.M)[1:] if re.match(r"Pattern \d+, share \d+: yes posts", p))
    return f, re.split(r"^### ", part, flags=re.M)[int(k)]
os.makedirs(out, exist_ok=True)
tried = lambda r: r["already_did"].strip().lower() not in ("", "nothing stated")
for p, name in names.items():
    mine = [r for r in posts if r["main_pattern"] == p]; rows = [r for r in forms if r["pattern"] == p]
    L = [f"# Numbers for pattern {p}, by the child's age: {name}", "",
         f"Made by script from `{posts_f}` and the digests. Use these numbers as they are.", "",
         f"On-niche posts in the whole sample: {len(posts):,}. Mainly about this pattern: **{len(mine)}**.", ""]
    for g in G:
        m = [r for r in mine if grp[r["post_id"]] == g]; n = len(m)
        L += [f"## {g}", "",
              f"- This pattern: **{n} of the {tot[g]:,}** on-niche posts about a child of this age ({round(100 * n / tot[g])}%)",
              f"- Of those {n}, posts that name something already tried (the reader's column): **{sum(map(tried, m))} of {n}**",
              f"- Of those {n}, posts that name something paid for (the reader's column): **{sum(1 for r in m if r['paid'].strip().lower() == 'yes')} of {n}**"]
        L += [f"  - {r['post_id']} ({r['stage']}): {r['paid_what']}" for r in m if r["paid"].strip().lower() == "yes"] + [""]
        rs = sorted([r for r in rows if int(r[g]) > 0], key=lambda r: -int(r[g]))
        if rs:
            L += [f"### Forms with posts at this age ({len(rs)} rows, {sum(int(r[g]) for r in rs)} posts)", "",
                  "Row = reading/digest.form. \"Elsewhere\" = the form's posts at the other ages; they do not count here.", "",
                  "| Row | Posts at this age | Elsewhere | Form, as the digest words it | Quotes of the form from this age |", "|---|---|---|---|---|"]
            for r in rs:
                ids = [i for i in dict.fromkeys(re.findall(ID, digest_parts(r["row"])[1])) if qgrp(i) == g]
                L.append(f"| {r['row']} | {r[g]} | {int(r['listed']) - int(r[g])} | {r['form']} | {' '.join(ids) or 'none'} |")
            L.append("")
    # quotes of the "across" parts, per group
    L += ["## Quotes about tried, told by others, bought and feeling, by age", "",
          "From the digests' \"across the yes posts\" parts. The digests count these tags per share, not per age: there is no count per age for \"told by others\" or \"feeling\".", ""]
    for f in sorted(glob.glob(f"{niche}/evidence/{rnd}/*/digest-*.md")):
        t = open(f, encoding="utf-8").read()
        for part in re.split(r"^## ", t, flags=re.M)[1:]:
            if not re.match(rf"Pattern {p}, share \d+: across the yes posts", part): continue
            L += [f"`{f}`:", ""]
            for sub in re.split(r"^### ", part, flags=re.M)[1:]:
                h = sub.split("\n", 1)[0].strip(); ids = list(dict.fromkeys(re.findall(ID, sub)))
                for g in G:
                    x = [i for i in ids if qgrp(i) == g]
                    if x: L.append(f"- {h}; {g}: {' '.join(x)}")
            L.append("")
    open(f"{out}/numbers-{int(p):02d}.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"{len(names)} sheets in {out}; group totals {tot}")

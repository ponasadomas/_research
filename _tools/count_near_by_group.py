#!/usr/bin/env python3
"""Count, per group of stages, the posts on the niche and the posts near it, by the reader's reason.

  count_near_by_group.py <posts.tsv> @<groups file> <out folder>

Prints one table per group and writes <out folder>/near-<group>.tsv: every near post of
the group with its reason, what it is about, what the parent wants and what was tried,
as the reader noted them. No post is read again.
"""
import csv, os, re, sys, collections

csv.field_size_limit(10**9)
posts, gfile, out = sys.argv[1], sys.argv[2].lstrip("@"), sys.argv[3]
groups = [(l.split("=")[0], set(l.strip().split("=")[1].split("|"))) for l in open(gfile) if "=" in l]
rows = list(csv.DictReader(open(posts), delimiter="\t"))
os.makedirs(out, exist_ok=True)
for name, stages in groups:
    sub = [r for r in rows if r["stage"] in stages and r["mark"] in ("yes", "near")]
    near = [r for r in sub if r["mark"] == "near"]
    c = collections.Counter(r["border"] for r in near)
    print(f"\n{name}: {len(sub)} posts about a child of this age; on the niche {len(sub) - len(near)}, near {len(near)}")
    print(f"  on the niche\t{len(sub) - len(near)}\t{100 * (len(sub) - len(near)) / len(sub):.0f}%")
    for k, n in c.most_common(): print(f"  {k}\t{n}\t{100 * n / len(sub):.0f}%")
    print(f"  near posts that tie to development: {sum(1 for r in near if r['ties_to_development'] == 'yes')}; with quotes: {sum(1 for r in near if r['quotes'] not in ('', '0'))}")
    f = os.path.join(out, "near-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") + ".tsv")
    with open(f, "w") as fh:
        fh.write("post_id\tborder\tstage\tties_to_development\tabout\twants\talready_did\n")
        for r in sorted(near, key=lambda r: (r["border"], r["post_id"])):
            fh.write("\t".join(r[k] for k in ("post_id", "border", "stage", "ties_to_development", "about", "wants", "already_did")) + "\n")

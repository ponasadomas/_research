#!/usr/bin/env python3
"""Make the numbers sheet for the opening of findings pages written per group of stages.
  python3 -I _tools/make_stage_opening_numbers.py <posts.tsv> <patterns.tsv> @<groups file> <out.md>
Per group: on-niche posts, posts per main pattern (largest first), posts per stage inside
the group, per subreddit, what the writers say about who they are, posts that name
something already tried, and every post that names something paid for with its pattern."""
import collections, csv, sys
posts_f, pat_f, gfile, out = sys.argv[1:5]
G = []; of = {}
for l in open(gfile[1:], encoding="utf-8"):
    if l.strip():
        lab, st = l.strip().split("=", 1); G.append(lab)
        for s in st.split("|"): of[s] = lab
P = [r for r in csv.DictReader(open(posts_f, encoding="utf-8"), delimiter="\t") if r["mark"] == "yes"]
names = {r[0]: r[1] for r in (l.split("\t") for l in open(pat_f).read().split("\n")[1:] if l.strip())}
L = ["# Numbers for the opening of each age's findings page", "", f"Made by script from `{posts_f}`. Use these numbers as they are.", "",
     f"On-niche posts in the whole sample: {len(P):,}. With no age stated or an age outside the groups: {sum(1 for r in P if r['stage'] not in of)} (left out below).", ""]
def table(title, c, n, top=None):
    r = [f"### {title}", "", "| | Posts | Share |", "|---|---|---|"]
    r += [f"| {k} | {v} | {round(100 * v / n)}% |" for k, v in c.most_common(top)]
    return r + [""]
for g in G:
    m = [r for r in P if of.get(r["stage"]) == g]; n = len(m)
    L += [f"## {g}", "", f"On-niche posts about a child of this age: **{n:,}**", ""]
    L += table("Main pattern", collections.Counter(names[r["main_pattern"]] for r in m), n)
    L += table("The child's age inside the group (the reader's value)", collections.Counter(r["stage"] for r in m), n)
    L += table("Subreddit", collections.Counter(r["subreddit"] for r in m), n)
    L += table("Who the writer says they are (the reader's value; the two readings used these values differently, so do not compare ages on it)", collections.Counter(r["speaker"] for r in m), n)
    t = sum(1 for r in m if r["already_did"].strip().lower() not in ("", "nothing stated"))
    paid = [r for r in m if r["paid"].strip().lower() == "yes"]
    L += [f"- Posts that name something already tried: **{t} of {n:,}** ({round(100 * t / n)}%)",
          f"- Posts that name something paid for: **{len(paid)} of {n:,}** ({100 * len(paid) / n:.1f}%)", ""]
    L += [f"  - {r['post_id']} ({r['stage']}; {names[r['main_pattern']]}): {r['paid_what']}" for r in paid] + [""]
open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"{out}: {len(G)} groups")

#!/usr/bin/env python3
"""Join the parts of a findings page: one part per pattern and one part that cuts across.
  python3 -I _tools/join_findings_parts.py <parts dir> <patterns.tsv> <out page.md>
  (run from ~/GitHub/_research)
<parts dir> holds cross.md (Limits, the groups before the patterns, the groups after them)
and pattern-NN.md (one group and a Coverage table each). patterns.tsv has the columns
pattern, name, all, ...: patterns go in by size, pattern 0 last. The groups of cross.md
named in AFTER come after the patterns; its other groups come before them."""
import re, sys
parts, tsv, out = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
AFTER = ("Who writes", "Paying", "Next to the niche")
def groups(text):
    p = re.split(r"^## (.*)$", text, flags=re.M)
    return p[0], [(p[i].strip(), p[i + 1].strip("\n")) for i in range(1, len(p) - 1, 2)]
head, cross = groups(open(f"{parts}/cross.md", encoding="utf-8").read())
rows = [l.split("\t") for l in open(tsv).read().split("\n")[1:] if l.strip()]
order = sorted(rows, key=lambda r: (r[0] == "0", -int(r[2])))
page = [head.strip(), ""]; cover = []
for name, body in cross:
    if name not in AFTER and name != "Coverage": page += [f"## {name}", "", body, ""]
for r in order:
    _, gs = groups(open(f"{parts}/pattern-{int(r[0]):02d}.md", encoding="utf-8").read())
    for name, body in gs:
        if name == "Limits": continue
        if name == "Coverage":
            cover += [re.sub(r"^\| ", f"| {r[1]}, ", l, 1) for l in body.split("\n") if l.startswith("|") and not re.match(r"\|\s*-", l) and not l.startswith("| Section")]
        else: page += [f"## {name}", "", body, ""]
for name, body in cross:
    if name in AFTER: page += [f"## {name}", "", body, ""]
page += ["## Coverage", "", "<details>", "<summary>Every heading of the 26 sections, and where it went</summary>", "", "| Pattern, section | Heading | Went to |", "|---|---|---|"] + cover + ["", "</details>"]
open(out, "w", encoding="utf-8").write("\n".join(page) + "\n")
print(f"joined {len(order)} pattern parts and cross.md into {out}: {len(cover)} coverage rows")

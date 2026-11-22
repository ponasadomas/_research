#!/usr/bin/env python3
"""Check the counts of one pattern's part of a findings page (form of 2026-11-21).
  python3 -I _tools/verify_part.py <part.md> <label>=<posts> [<label>=<posts> ...]
For each label (the start of a finding's heading, for example "Under 2 years"), the
"How many" numbers of the findings whose heading starts with it must each be out of
<posts> and sum to <posts>."""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); problems = []
blocks = [(b.split("\n")[0].strip(), b) for b in re.split(r"^### ", t.split("\n## Coverage")[0], flags=re.M)[1:]]
for arg in sys.argv[2:]:
    label, total = arg.rsplit("=", 1); total = int(total); got = []
    for name, b in blocks:
        if not name.startswith(label + ":"): continue
        m = re.search(r"^\*\*How many:\*\* (\d[\d,]*) of (?:the )?(\d[\d,]*) ", b, re.M)
        if not m: problems.append(f'"{name[:60]}": no "How many" line'); continue
        n, of = (int(x.replace(",", "")) for x in m.groups()); got.append(n)
        if of != total: problems.append(f'"{name[:60]}": counted out of {of}, not {total}')
    if not got: problems.append(f'no finding starts with "{label}:"')
    elif sum(got) != total: problems.append(f'"{label}" findings sum to {sum(got)}, not {total}')
print(f"{sys.argv[1].split('/')[-1]}: sums " + ("OK" if not problems else "FAIL")); [print("  " + p) for p in problems]
sys.exit(1 if problems else 0)

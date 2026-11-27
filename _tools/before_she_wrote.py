#!/usr/bin/env python3
"""Before she wrote: split the posts of a set of stages for readers, and check a reader's file.

  split <posts.tsv> <raw dir> <out dir> <readers> <stage> [<stage> ...]
  check <reader tsv> <in dir> <reader number>

Each reader notes, per post, what happened just before the parent wrote, when and where
they write, and whom they already asked, each with the sentence that shows it. The check
tests that every post is there once and every quoted sentence is in its post.
"""
import csv, glob, json, os, re, sys

csv.field_size_limit(10**9)
COLS = ["post_id", "before", "before_quote", "when_where", "when_where_quote", "asked", "asked_quote"]
PER_FILE = 28


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def split(posts, raw, out, readers, stages):
    ids = [r["post_id"] for r in csv.DictReader(open(posts), delimiter="\t")
           if r["mark"] == "yes" and r["stage"] in stages]
    want, text = set(ids), {}
    for f in sorted(glob.glob(os.path.join(raw, "*.posts.jsonl"))):
        for line in open(f):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("id") in want and d["id"] not in text:
                text[d["id"]] = (d.get("title") or "", d.get("selftext") or "")
    missing = [i for i in ids if i not in text]
    if missing:
        sys.exit("no text for: " + " ".join(missing))
    ids.sort()
    for n in range(readers):
        mine = ids[n::readers]
        for k in range(0, len(mine), PER_FILE):
            name = os.path.join(out, "reader-%d-part-%02d.txt" % (n + 1, k // PER_FILE + 1))
            with open(name, "w") as fh:
                for i in mine[k:k + PER_FILE]:
                    fh.write("=== POST %s ===\nTITLE: %s\n\n%s\n\n" % (i, text[i][0], text[i][1]))
        print("reader %d: %d posts" % (n + 1, len(mine)))


def check(tsv, indir, n):
    posts = {}
    for f in sorted(glob.glob(os.path.join(indir, "reader-%s-part-*.txt" % n))):
        for m in re.finditer(r"=== POST (\S+) ===\n(.*?)(?=\n=== POST |\Z)", open(f).read(), re.S):
            posts[m.group(1)] = norm(m.group(2))
    problems, seen = [], set()
    lines = open(tsv).read().split("\n")
    if lines[0].split("\t") != COLS:
        problems.append("line 1 must be: " + "\t".join(COLS))
    for ln, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        c = line.split("\t")
        if len(c) != len(COLS):
            problems.append("line %d: %d fields, need %d" % (ln, len(c), len(COLS)))
            continue
        i = c[0]
        if i not in posts:
            problems.append("line %d: %s is not one of your posts" % (ln, i))
            continue
        if i in seen:
            problems.append("line %d: %s is there twice" % (ln, i))
        seen.add(i)
        for what, quote in ((c[1], c[2]), (c[3], c[4]), (c[5], c[6])):
            if not what.strip() or not quote.strip():
                problems.append("line %d: %s has an empty field" % (ln, i))
            elif (what.strip().lower() == "not stated") != (quote.strip().lower() == "not stated"):
                problems.append('line %d: %s: "not stated" must be in both the note and its quote' % (ln, i))
            elif quote.strip().lower() != "not stated" and norm(quote) not in posts[i]:
                problems.append("line %d: %s: not in the post word for word: %s" % (ln, i, quote[:70]))
    for i in sorted(set(posts) - seen):
        problems.append("missing post: " + i)
    if problems:
        print("\n".join(problems))
        sys.exit("%d problems" % len(problems))
    print("OK: %d posts" % len(seen))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "split":
        split(a[1], a[2], a[3], int(a[4]), set(a[5:]))
    elif a and a[0] == "check":
        check(a[1], a[2], a[3])
    else:
        sys.exit(__doc__)

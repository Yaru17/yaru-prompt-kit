"""Search the bundled prompt library offline. Standard library only.

  python search.py "tiktok hook"            list matches
  python search.py "logo" --type IMAGE      TEXT, STRUCTURED or IMAGE
  python search.py --show 412               print one prompt in full
"""
import argparse
import csv
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data/prompts.csv"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="*")
    ap.add_argument("--type", type=str.upper, choices=["TEXT", "STRUCTURED", "IMAGE"])
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--show", type=int, metavar="ID")
    a = ap.parse_args()
    csv.field_size_limit(10**8)
    with open(DATA, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if a.show is not None:
        if not 1 <= a.show <= len(rows):
            sys.exit(f"No prompt {a.show}. IDs run from 1 to {len(rows)}.")
        r = rows[a.show - 1]
        print(f"# {r['act'].strip()}\ncontributor: {r['contributor']} | type: {r['type']}\n\n{r['prompt']}")
        return

    words = re.findall(r"\w+", " ".join(a.query).lower())
    if not words:
        ap.error("give search words or --show ID")
    hits = []
    for i, r in enumerate(rows, 1):
        if a.type and r["type"] != a.type:
            continue
        title, body = r["act"].lower(), r["prompt"].lower()
        found = [w for w in words if w in title or w in body]
        if not found:
            continue
        in_title = sum(w in title for w in words)
        early = sum(w in body[:400] for w in words)
        hits.append((len(found) * 10 + in_title * 8 + early * 3, -len(body), i, r))
    hits.sort(key=lambda h: h[:2], reverse=True)
    print(f"{len(hits)} matches, showing {min(len(hits), a.limit)}")
    for _, size, i, r in hits[: a.limit]:
        snippet = " ".join(r["prompt"].split())[:140]
        print(f"\n[{i}] {r['act'].strip()}  ({r['type']}, {-size} chars, by {r['contributor']})\n    {snippet}")


if __name__ == "__main__":
    main()

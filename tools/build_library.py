"""Rebuild the prompt library from a fresh prompts.chat clone.

Usage: python tools/build_library.py path/to/prompts.chat/prompts.csv
"""
import csv
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "plugins/yaru-prompt-kit/skills/prompt-library/data/prompts.csv"

# Entries left out: jailbreaks, adult themes, betting, digging into people.
SKIP_TITLES = re.compile(
    r"unconstrained ai model|^chimera ai|bnwo|niche adult relationship|quant edge engine|betting|"
    r"^odds daily|^subvert$|^good for us$|garter portrait|rooftop pool portrait|osint|"
    r"^research connections|brotherhood pressure",
    re.I,
)
# Entries that carry someone else's licence terms, or a personal email address.
SKIP_TEXT = re.compile(
    r"LICENSE\.txt|all rights reserved|license:\s*proprietary|"
    r"[\w.+-]+@(gmail|yahoo|hotmail|outlook)\.\w+",
    re.I,
)


def main(src):
    csv.field_size_limit(10**8)
    with open(src, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    kept, seen, dropped = [], set(), []
    for r in rows:
        body = r["prompt"].strip()
        if not body or SKIP_TITLES.search(r["act"].strip()) or SKIP_TEXT.search(body):
            dropped.append(r["act"].strip())
        elif body in seen:
            dropped.append(r["act"].strip() + " (duplicate)")
        else:
            seen.add(body)
            kept.append(r)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(kept)
    print(f"{len(rows)} read, {len(kept)} kept, {len(dropped)} left out")
    for t in dropped:
        print("  -", t)


if __name__ == "__main__":
    main(sys.argv[1])

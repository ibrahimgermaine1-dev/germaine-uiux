#!/usr/bin/env python3
"""Read-only local search over the Germaine UI/UX Skill corpus (v2).

    python search_corpus.py "type scale"
    python search_corpus.py --spoken "ease out"
    python search_corpus.py --captions "12 columns"
    python search_corpus.py --all "contrast"
    python search_corpus.py --rules --limit 100 "grid"
"""

from __future__ import annotations

import argparse
from pathlib import Path

BASE = Path(__file__).resolve().parent
REF = BASE / "references"
FILES = {
    "rules": REF / "DESIGN_RULES.md",
    "spoken": REF / "SPOKEN_TEXT.md",
    "captions": REF / "CAPTIONS_TEXT.md",
    "numbers": REF / "SLIDE_NUMBERS.md",
}


def main() -> None:
    ap = argparse.ArgumentParser(description="Search the local verbatim corpus (read-only).")
    ap.add_argument("terms", nargs="+", help="literal words, all must appear (case-insensitive)")
    ap.add_argument("--spoken", action="store_true")
    ap.add_argument("--captions", action="store_true")
    ap.add_argument("--rules", action="store_true")
    ap.add_argument("--numbers", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--limit", type=int, default=40)
    args = ap.parse_args()

    if not (args.spoken or args.captions or args.rules or args.numbers or args.all):
        args.rules = True
    if args.all:
        args.spoken = args.captions = args.rules = args.numbers = True

    needles = [t.lower() for t in args.terms]
    total = 0
    for name, path in FILES.items():
        if not getattr(args, name, False) or not path.exists():
            continue
        print(f"\n=== {name.upper()} :: {path.name} ===")
        shown = 0
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for n, line in enumerate(fh, 1):
                low = line.lower()
                if all(x in low for x in needles):
                    print(f"{path.name}:{n}: {line.rstrip()[:400]}")
                    shown += 1
                    total += 1
                    if shown >= args.limit:
                        print(f"... stopped after {shown} matches in this file")
                        break
        if shown == 0:
            print("(no matches)")
    print(f"\nTOTAL MATCHES SHOWN: {total}")


if __name__ == "__main__":
    main()

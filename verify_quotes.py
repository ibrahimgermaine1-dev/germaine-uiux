#!/usr/bin/env python3
"""Verify that quoted rules in an agent output exist verbatim in the corpus.

Usage:
    python verify_quotes.py path/to/agent-output.md
    python verify_quotes.py path/to/agent-output.md --numbers
    cat output.md | python verify_quotes.py

Read-only, local, no network. Exits 1 if any checked quote fails.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
REF = BASE / "references"
CORPUS = [
    REF / "DESIGN_RULES.md",
    REF / "SPOKEN_TEXT.md",
    REF / "CAPTIONS_TEXT.md",
    REF / "SLIDE_NUMBERS.md",
]

QUOTE = re.compile(r'"([^"\n]{8,})"|[\u201c]([^\u201d\n]{8,})[\u201d]')
NUMBER = re.compile(
    r"\b\d+(?:[.,]\d+)*\s*(?:%|percent|px|rem|em|ms|milliseconds?|seconds?|pt|"
    r"points?|times?|x|columns?|rows?|degrees?|deg|:1)\b",
    re.I,
)


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify quoted rules against the Germaine corpus.")
    ap.add_argument("path", nargs="?", help="agent output file; reads stdin when omitted")
    ap.add_argument("--numbers", action="store_true", help="also check numeric expressions with units")
    args = ap.parse_args()

    text = Path(args.path).read_text(encoding="utf-8", errors="replace") if args.path else sys.stdin.read()
    corpus = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in CORPUS if p.exists())

    quotes = []
    for m in QUOTE.finditer(text):
        q = (m.group(1) or m.group(2) or "").strip()
        if q and q not in quotes:
            quotes.append(q)

    fails = []
    print(f"Checking {len(quotes)} distinct quoted strings...")
    for q in quotes:
        ok = q in corpus
        print(("PASS  " if ok else "FAIL  ") + repr(q[:160]))
        if not ok:
            fails.append(q)

    if args.numbers:
        nums = sorted(set(m.group(0).strip().lower() for m in NUMBER.finditer(text)))
        print(f"\nChecking {len(nums)} numeric expressions with units...")
        for n in nums:
            ok = n in corpus.lower()
            print(("PASS  " if ok else "FAIL  ") + repr(n))
            if not ok:
                fails.append(n)

    print("\n" + "=" * 60)
    if fails:
        print(f"RESULT: FAILED — {len(fails)} item(s) not found verbatim in the corpus.")
        print("Remove or correct each failing quote before marking the task complete.")
        sys.exit(1)
    print("RESULT: PASSED — every checked quote is present verbatim in the corpus.")


if __name__ == "__main__":
    main()

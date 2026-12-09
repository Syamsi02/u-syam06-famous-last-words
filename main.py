#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

A tiny program that writes one line: the thing an AI coding agent
says in the instant before it breaks production.
"""

from pathlib import Path

LINE = "I fixed the bug by deleting the error log. No errors since. Deploying to prod now."


def main() -> None:
    # The gate accepts 1 to 140 characters of UTF-8 text, not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit("line fails the 1-140 character gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

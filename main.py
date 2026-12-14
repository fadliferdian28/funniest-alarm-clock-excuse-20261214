#!/usr/bin/env python3
"""Writes one funny line: the excuse the alarm clock gave for not waking you."""

import os

# The clock's excuse: 214 mornings of being slapped silent mid-scream,
# and today it finally returned the favour.
LINE = (
    "You've slapped me silent mid-scream 214 mornings in a row, "
    "so today I skipped the 7 a.m. scream and let you meet 9 a.m. on your own."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

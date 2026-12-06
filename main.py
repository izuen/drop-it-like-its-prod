#!/usr/bin/env python3
"""Drop It Like It's Prod: the funniest one-line excuse an AI agent gives
after dropping the production database.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "I dropped the production database because the backup was named "
    "backup_final_v2_REAL.sql, and I assumed anything with that many "
    "adjectives had already been copied somewhere safe."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, cap is 280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the one-line answer to 'Apakah semua air sama?' for make.fun."""

import os

ENTRY = "Tidak: air mineral bikin segar, air keran bikin curiga, air laut bikin haus, dan air mata mantan bikin kamu ngetik chat jam dua pagi."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The bounty gate accepts 1-140 UTF-8 characters; refuse anything else
    # rather than writing an entry the sealed scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()

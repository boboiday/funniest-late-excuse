#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt."""

import os

ENTRY = "My neighbour's toddler hid my left shoe in the fridge, beside the eggs, like it belonged there."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    if line != line.strip() or not line:
        raise ValueError("entry must be a single non-empty line without surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

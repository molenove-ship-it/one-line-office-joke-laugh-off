#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off - make.fun entry (program/v1).

Writes one joke about office life, a single line of at most 200
characters, to /output/entry.txt. Deterministic: no input, no network,
no randomness.
"""
import os

ENTRY = "My manager called me 'a real self-starter', which is how you praise someone you never help."

# The bounty gate: /output/entry.txt must hold one joke of 1-200
# characters on a single line. Fail loudly here instead of submitting
# a joke the judge would never see.
if not (1 <= len(ENTRY) <= 200):
    raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")
if len(ENTRY.split()) > 25:
    raise ValueError(f"entry must be at most 25 words, got {len(ENTRY.split())}")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

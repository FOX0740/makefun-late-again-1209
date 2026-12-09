#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one original, funny, believable one-line excuse for arriving
late to /output/entry.txt. Python 3.13 standard library only.
"""

import os
import sys

ENTRY = "I left on time, but my elevator decided to visit every floor like it was saying goodbye."
OUTPUT_PATH = "/output/entry.txt"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, a single line giving an excuse for arriving late.
MAX_CHARS = 140


def main() -> int:
    os.umask(0o022)  # outputs are world-readable
    entry = ENTRY.strip()
    assert entry, "entry must not be empty"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} characters, must be 1-{MAX_CHARS}"
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")

    # Read-back verification: re-read the file and assert it matches
    # the entry exactly and stays within the gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == entry + "\n", "read-back mismatch: file content differs"
    assert written.strip() == entry, "read-back mismatch after strip"
    assert 1 <= len(written.strip()) <= MAX_CHARS, "read-back gate check failed"
    assert written.strip(), "read-back must not be only white space"
    # Byte-level check: the file must be plain UTF-8 with no stray bytes,
    # and the entry must be exactly one sentence.
    assert written.encode("utf-8").decode("utf-8") == written, "not valid UTF-8"
    assert entry.count(".") == 1 and entry.endswith("."), "entry must be one sentence"

    print(entry)
    print(f"chars={len(entry)} (gate: 1-{MAX_CHARS})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

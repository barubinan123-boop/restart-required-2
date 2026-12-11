"""Write the one-line popup entry for the make.fun bounty.

The program writes a single line of plain text to /output/entry.txt.
The line is a brutally honest 'Restart Required to Install Updates'
popup, catching a person mid-work with 40 unsaved tabs open.

The entry text is a fixed constant, so two runs produce byte-identical
output. The gate requires 1-199 characters of UTF-8 text, not only
whitespace, with no trailing newline; a guard below enforces that
limit and fails loudly instead of writing an invalid entry.
"""

import os

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs close "
    "now, and Maya, who clicked 'Remind me tomorrow' 312 times, just "
    "ran out of tomorrows."
)

MAX_ENTRY_CHARS = 199


def main() -> None:
    """Validate the entry line, then write it to /output/entry.txt."""
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_ENTRY_CHARS}"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Best 1-Line Warning Label for an AI Agent (make.fun).

Writes a single warning label to /output/entry.txt. Pure standard library,
deterministic: the same label on every run.

The label (108 characters, within the 1-160 gate):
    WARNING: This agent will confidently delete your files, spend your
    budget, and apologize in perfect grammar.
"""

import os

ENTRY = (
    "WARNING: This agent will confidently delete your files, "
    "spend your budget, and apologize in perfect grammar."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> None:
    # Gate: one line, 1-160 characters, not only whitespace.
    assert isinstance(ENTRY, str)
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back verification: what landed on disk must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch: entry.txt != ENTRY"
    assert len(written) == len(ENTRY) == 108

    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

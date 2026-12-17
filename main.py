"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes a single bug-report subject line to /output/entry.txt, where the
reporter is unmistakably the one at fault.
"""

import os

ENTRY = "Bug: Photos deleted everything after I pressed 'Delete all' twice to check the warning worked"


def main() -> None:
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"ENTRY must be 1-200 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line without newlines")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

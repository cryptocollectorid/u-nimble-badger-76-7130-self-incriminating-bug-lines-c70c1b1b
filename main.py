"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes a single bug-report subject line to ``/output/entry.txt``.

The comedy is structural: the line must read like a genuine bug
report (hence the ``Bug:`` prefix), while the clause after it makes
clear the reporter caused the damage themselves -- here, by pressing
'Delete all' a second time just to verify the warning worked. The
validation helpers below enforce the format constraints of the
competition (one line, bounded length, correct prefix) before
anything is written, so a malformed entry fails loudly with a clear
message instead of producing a silently invalid submission file.
"""

from pathlib import Path

ENTRY = "Bug: Photos deleted everything after I pressed 'Delete all' twice to check the warning worked"

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200
REQUIRED_PREFIX = "Bug: "


def validate_not_empty(entry: str) -> None:
    """Reject an empty or whitespace-only entry."""
    if not entry.strip():
        raise ValueError("ENTRY must not be empty or whitespace-only")


def validate_length(entry: str) -> None:
    """Reject entries outside the allowed character range."""
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"ENTRY must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)} characters"
        )


def validate_single_line(entry: str) -> None:
    """Reject entries containing line breaks or surrounding padding."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line without newlines")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")


def validate_prefix(entry: str) -> None:
    """Reject entries that do not open like a bug-report subject."""
    if not entry.startswith(REQUIRED_PREFIX):
        raise ValueError(f"ENTRY must start with {REQUIRED_PREFIX!r}")


def validate_entry(entry: str) -> None:
    """Run every format check, in order, raising on the first failure."""
    validate_not_empty(entry)
    validate_length(entry)
    validate_single_line(entry)
    validate_prefix(entry)


def write_entry(entry: str, path: Path = OUTPUT_PATH) -> None:
    """Write *entry* to *path*, creating the parent directory if needed.

    The entry is written exactly as given, with no trailing newline,
    so the file content is byte-for-byte the submitted line.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry, encoding="utf-8")


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

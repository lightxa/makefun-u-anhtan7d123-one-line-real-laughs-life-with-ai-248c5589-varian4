#!/usr/bin/env python3
"""Write one short, true to life line about living with AI.

The entry is deliberately small and deterministic. It uses only the
Python standard library, reads no input, touches no network, and
always produces the same single line of text.
"""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 140

# The joke turns on a quiet reversal. The assistant handles the
# thoughtful chores, yet the mother still asks the most human
# question of all, whether her child is eating properly.
ENTRY = (
    "My AI drafts replies to my mum, remembers her birthday, and "
    "orders flowers; she thanked it by name and asked if I was eating."
)


def validate_entry(text):
    """Return the entry after checking the one line contract."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(cleaned) <= MAX_LENGTH:
        raise ValueError("entry length is outside the allowed range")
    return cleaned


def build_entry():
    """Build the final entry text from its fixed parts."""
    return validate_entry(ENTRY)


def write_entry(path=OUTPUT_PATH):
    """Write the validated entry to the required output path."""
    entry = build_entry()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")
    return entry


def main():
    """Run the entrypoint and echo the line for local checking."""
    entry = write_entry()
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

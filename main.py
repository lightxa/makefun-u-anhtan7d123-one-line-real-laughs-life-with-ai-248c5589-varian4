"""One original line about daily life with an AI assistant."""

import os

LINE = (
    "My AI drafts replies to my mum, remembers her birthday, and orders "
    "flowers; she thanked it by name and asked if I was eating."
)


def checked_line() -> str:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    return line


def write_entry() -> None:
    text = checked_line()
    targets = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    last_error = None
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    write_entry()

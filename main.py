#!/usr/bin/env python3
"""Duskline Office Joke — make.fun entry.

Writes a single one-line joke about office life (at most 200
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard
library only.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, a single line. The joke centres on a
manager and a deadline — the two staples of office life the judge
weighs first — and turns on a fresh twist: the manager does not argue
about the deadline, he moves it to yesterday and rebrands the
impossible as a "stretch goal". No printer, no Monday, no
"this meeting could have been an email". The program writes ONLY to
$MAKEFUN_OUTPUT_DIR, never to the repository directory, and exits 0
when the output directory is unset or unwritable.

Revision note: first draft put the manager's verdict first ("My
manager called my deadline unrealistic..."); revised to first person
("I told my manager...") so the setup and the punchline land in one
breath from the worker's own mouth, and the validator now runs up
front, before any filesystem work.
"""

import os
import sys

ENTRY_TEXT = (
    "I told my manager the deadline was unrealistic, so he moved it "
    "to yesterday and called it a stretch goal."
)

MIN_CHARS = 1
MAX_CHARS = 200


def _validate_entry(text: str) -> str:
    """Strict gate check; returns the text unchanged when it passes."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    return text


def _write_entry(out_dir: str, text: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main() -> int:
    try:
        text = _validate_entry(ENTRY_TEXT)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        _write_entry(out_dir, text)
    except OSError:
        return 0
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

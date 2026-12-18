#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument — entry program.

Writes the one reply that ends a heated group chat to $ENTRY_OUTPUT
(default /output/entry.txt) as UTF-8 text with no trailing newline.
The line is a fixed constant: no network access, no randomness, so
every run produces byte-identical output.

Before writing, the program validates the competition gates: a single
line, 1-280 characters, at most 25 words, with no leading/trailing
whitespace and no tab characters (either would silently inflate the
character count and break byte-identical output). After writing, it
reads the file back and verifies the contents match exactly.

The joke is a reply trap: silence is rewarded with pizza, while the
next person to type volunteers to host Christmas, cook, and explain
the whole thread to Grandma — so the rational move is to stop typing,
which is the only way a group chat ever actually ends.

Revision note on the fixed line's mechanism: it is a silence-reward
versus reply-penalty escalation chain in two beats. Beat one pays
everyone who stops typing ("Silence gets pizza"), making quiet the
winning move. Beat two loads the entire cost onto whoever breaks
that silence, and the penalty escalates in three steps — hosting
Christmas (the venue and the bill), cooking (the labour), then
explaining this to Grandma (the social reckoning). Each step is
worse than the last, so nobody wants to be the next reply, and the
argument dies because continuing it has become the most expensive
option in the chat.

Usage:
    python3 main.py                            # writes /output/entry.txt
    ENTRY_OUTPUT=/tmp/group-entry.txt python3 main.py  # local check
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Silence gets pizza. Next reply hosts Christmas, cooks, "
    "and explains this to Grandma."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} outside 1-280 characters")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"entry has {words} words, over the 25-word limit")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8", newline="")

    written = out.read_text(encoding="utf-8")
    if written != ENTRY:
        print("error: read-back does not match entry", file=sys.stderr)
        return 1

    print(written)
    print(f"({len(written.split())} words, {len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

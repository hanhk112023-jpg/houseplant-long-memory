#!/usr/bin/env python3
"""The note a neglected houseplant leaves on the windowsill.

Polite on the surface, cutting underneath, with one concrete detail
of plant life — a succulent delivering the eulogy.
"""
import os
import sys

NOTE = (
    "No rush on the water — I've only been rehearsing my funeral "
    "since Tuesday, and the succulent already gave a lovely eulogy "
    "about your 'busy schedule.'"
)
LIMIT = 200  # a single line of at most 200 characters


def leave_note():
    text = " ".join(NOTE.split())
    assert len(text) <= LIMIT, "the note must stay one short line"
    assert "water" in text, "the grievance is, as ever, the watering"
    assert "succulent" in text, "one concrete detail of plant life"
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as out:
            out.write(text + "\n")
        os.chmod(path, 0o644)
    except OSError as exc:
        print(f"could not leave the note: {exc}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(leave_note())

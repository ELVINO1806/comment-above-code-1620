#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt."""

import os

ENTRY = "// This works because of a typo from 2017 that the database now depends on. Fixing the typo is a resume-generating event."

def check_length(text, minimum=1, maximum=200):
    """Return True when the entry fits the gate, else raise."""
    if not minimum <= len(text) <= maximum:
        raise SystemExit("entry length out of range: %d" % len(text))
    return True


check_length(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

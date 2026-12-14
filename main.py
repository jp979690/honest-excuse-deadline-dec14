#!/usr/bin/env python3
"""The honest excuse: one line a boss might actually accept.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 280-character gate first so an
over-long edit fails loudly here instead of silently in grading.
The confession is specific and small — polishing the easy part to
avoid the scary part — and it ends with the fix, not a complaint.
"""

import os

LIMIT = 280
LINE = (
    "I missed the deadline because I spent two days polishing the easy "
    "10% to avoid admitting the hard 90% scared me — it's done now, and "
    "next time I'll flag it on day one instead of decorating my panic."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

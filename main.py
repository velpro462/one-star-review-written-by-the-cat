#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt (gate: 1-130 UTF-8 characters, not only whitespace).
"""

import os

REVIEW = "One star. He stole my chair, hogs my keyboard, ignores me for hours \u2014 then docked my pay for napping at 3 p.m."
# Gate: 1-130 characters. This review is 110 characters, 23 words:
# the cat's grievance is the stolen chair and hogged keyboard, and the
# punchline treats the cat like an employee docked for its 3 p.m. nap.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)

if __name__ == "__main__":
    main()

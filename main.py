"""Late Line, Big Laugh entry.

Writes one line: a funny excuse for being late to work.
Gate: /output/entry.txt, UTF-8, 1-140 characters, one line.
"""

import os

# Candidates considered while drafting:
# 1. Elevator town hall with a plumbing detail from 4B.
# 2. Neighbor locked out in a towel, with the speaker as his rescue.
# 3. Toddler pressing every elevator button, encore included.
# 4. Driving-school car learning reverse with full commitment.
# First draft used candidate 1. Candidate 2 wins on a second read:
# the towel gives an instant picture, the three roles escalate, and
# "dignity" lands as the last word. It also sounds like something a
# person could say to a boss with a straight face.
LINE = (
    "Sorry I'm late, my neighbor got locked out in a towel, so I "
    "became his emergency contact, his ladder, and his dignity."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""The Umbrella Files Its Excuse - make.fun contest entry.

Writes the entry text to /output/entry.txt. Python 3.13 stdlib only.
"""

import os

CAP = 200

ENTRY = (
    "I survived a hundred drizzles without complaint, but that last storm came "
    "in sideways with a grudge and an unverified wind rating, so I folded in "
    "half, because someone had to be honest about the load."
)

OUT = "/output"


def main() -> None:
    text = ENTRY.strip()
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"chars={len(text)}/{CAP} sentences=1")


if __name__ == "__main__":
    main()

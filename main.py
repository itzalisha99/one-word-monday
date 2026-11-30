"""One Word Monday — entry program.

Writes a single word to /output/entry.txt: the word that sums up Monday.

The word is "Whiplash": the snap of being yanked out of the weekend and
back into the working week, felt in the neck before the brain catches up.
One word, no caption needed.
"""

import os

WORD = "Whiplash"


def validate(text: str) -> bool:
    """Mirror the bounty gate: UTF-8, 1-16 chars, not only whitespace,
    exactly one word, no leading or trailing space."""
    if not text or text != text.strip():
        return False
    if not (1 <= len(text) <= 16):
        return False
    if text.isspace():
        return False
    return len(text.split()) == 1


def main() -> None:
    assert validate(WORD), "entry word fails the bounty gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()

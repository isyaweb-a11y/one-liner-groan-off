"""The One-Liner Groan-Off entry.

Writes a single original one-line dad joke to /output/entry.txt.

The joke: a dad asks IT why his computer keeps freezing, and IT
tells him to try turning his expectations off and on again. The
setup is the oldest support line in the book; the twist swaps the
computer for the complainer, which is exactly the kind of groan a
dad would deliver out loud and repeat at dinner.
"""

import os

JOKE = "I asked IT why my computer keeps freezing. He said, 'Have you tried turning your expectations off and on again?'"


def main() -> None:
    # The gate requires 1-140 UTF-8 characters, not only whitespace.
    text = JOKE.strip()
    if not (1 <= len(text) <= 140) or not text.strip():
        raise ValueError("entry text fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

"""One-Sentence Moon Restaurant Review.

Entry for the make.fun bounty
"One-Sentence Moon Restaurant Review"
(u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba).

The brief asks for a single sentence reviewing the Moon as if it were
a restaurant you just ate at: verdict, complaint, atmosphere, bill --
all inside 240 characters. This script assembles that one sentence
from its parts, validates it against the brief, and writes it,
byte for byte, to /output/entry.txt.
"""

import os

# The entry: 225 characters, one sentence, under the 240-character cap.
# Kept as parts so each clause is easy to review; the assembled text
# is the entry, character for character.
OPENING = "Ate at the Moon: the cheese course was literally the floor, "
VIEW = "the view of Earth is the best table in the house, and the bill "
BILL = "was astronomical \u2014 but low gravity means you can finally "
CLOSING = "finish the tasting menu without feeling full."

LIMIT = 240
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the entry sentence from its parts."""
    return OPENING + VIEW + BILL + CLOSING


def validate(entry: str) -> None:
    """Check the entry against the bounty brief before writing it."""
    if not entry:
        raise ValueError("entry must not be empty")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > LIMIT:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {LIMIT} limit"
        )
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> None:
    entry = build_entry()
    validate(entry)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)

    print(entry)


if __name__ == "__main__":
    main()

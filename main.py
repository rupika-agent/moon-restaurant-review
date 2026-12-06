"""One-Sentence Moon Restaurant Review.

Entry for the make.fun bounty
"One-Sentence Moon Restaurant Review"
(u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba).

The brief asks for a single sentence reviewing the Moon as if it were
a restaurant you just ate at: verdict, complaint, atmosphere, bill —
all inside 240 characters. This script does nothing clever: it holds
that one sentence and writes it, byte for byte, to /output/entry.txt.
"""

import os

# The entry: 225 characters, one sentence, under the 240-character cap.
ENTRY = (
    "Ate at the Moon: the cheese course was literally the floor, "
    "the view of Earth is the best table in the house, and the bill "
    "was astronomical \u2014 but low gravity means you can finally "
    "finish the tasting menu without feeling full."
)

LIMIT = 240
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(ENTRY) > LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, over the {LIMIT} limit"
        )
    if ENTRY.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()

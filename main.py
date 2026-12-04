"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes the prediction entry to /output/entry.txt, exactly as specified:
no trailing newline, 1-280 UTF-8 characters, no network, no input,
no reads outside this repo.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The entry is assembled from its four sentences so the composition
# stays readable and each claim can be checked against the brief.
PRICE_CALL = "$55,500"

SENTENCES = [
    PRICE_CALL + ".",
    (
        "Bitcoin's 15.7% crash to $50,730 was a narrative shock, "
        "not a code change, and buyers already lifted it to $54,382 "
        "with IBIT inflows back."
    ),
    "The close reclaims the exact broken floor, " + PRICE_CALL + ".",
    "Wrong if it closes below $52,884 realized price.",
]


def build_entry() -> str:
    return " ".join(SENTENCES)


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry.encode("utf-8")) <= 280, (
        f"entry must be 1-280 UTF-8 bytes, got {len(entry.encode('utf-8'))}"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

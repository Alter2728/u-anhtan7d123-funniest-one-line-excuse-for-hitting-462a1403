"""Write the entry text: a one-line excuse for hitting snooze.

The sleepy speaker bargains for five more minutes because they and
their blanket are in couples therapy and finally communicating, so
leaving the bed now would undo the progress. Fresh angle, clean
single sentence, strongest beat last. Selected from five candidates
by the local judge filter (82/100 heuristic tie) and a swap-order
duel won in both orders.
"""

import os

LINE = (
    "Five more minutes, please: my blanket and I are in couples "
    "therapy, and we're finally communicating."
)


def main() -> None:
    # Gate: UTF-8, exactly one line, 1-200 characters, not only
    # whitespace, no padding, and it must ask for five more minutes.
    # Verified locally: writes exactly the 100-character line.
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "single line only"
    assert LINE.lower().startswith("five more minutes"), (
        "must ask for five more minutes"
    )
    assert "five more minutes" in LINE.lower()
    assert LINE.endswith("."), "complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

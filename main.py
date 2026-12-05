"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt, as required by the competition gate (UTF-8 text,
1-240 characters).
"""

import os

# --- Entry text, built from named parts ---

PRICE_CALL = "$54,200."

REASONING = (
    "The bounce off the $50,990 low keeps holding, "
    "buyers defend $53,000, and weekend short-covering "
    "carries into Monday \u2014 wrong if $50,990 breaks again."
)

ENTRY_TEXT = PRICE_CALL + " " + REASONING

# Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
assert 1 <= len(ENTRY_TEXT) <= 240, (
    f"entry text is {len(ENTRY_TEXT)} chars, must be 1-240"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry text to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

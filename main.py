"""Pocket Treasure Day, written to /output/entry.txt.

The holiday is a name plus one celebration anyone can do today:
empty every coat pocket, line up the receipts and coins like
archaeology, and spend the found money on something warm.
"""

import os

HOLIDAY = (
    "Pocket Treasure Day: empty every coat pocket, line up the "
    "receipts and coins, and spend the found money on something warm."
)
GATE_MAX = 140
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    if not text.strip():
        raise ValueError("holiday text is empty")
    if len(text) > GATE_MAX:
        raise ValueError(f"holiday is {len(text)} chars, over {GATE_MAX}")
    if "\n" in text:
        raise ValueError("holiday must stay on one line")
    return text


def write_entry(text, path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    write_entry(check_gate(HOLIDAY))


if __name__ == "__main__":
    main()

"""Sock Reunion Day: one invented holiday, written to /output/entry.txt.

The holiday is a name plus one celebration anyone can do today:
rescue the lonely socks, reunite the pair that missed each other
most, and wear them out of the house like it was always the plan.
"""

import os

HOLIDAY = (
    "Sock Reunion Day: rescue every lonely sock from the drawer, "
    "then wear the pair that missed each other most."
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

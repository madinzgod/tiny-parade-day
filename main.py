"""Sock Reunion Day: one invented holiday, written to /output/entry.txt."""

import os

HOLIDAY = (
    "Sock Reunion Day: pair every lonely sock in the drawer, then "
    "wear the two that missed each other most."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOLIDAY)


if __name__ == "__main__":
    main()

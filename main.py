"""Tiny Parade Day: one invented holiday, written to /output/entry.txt."""

import os

HOLIDAY = (
    "Tiny Parade Day: march once around your kitchen, spoon held "
    "high, saluting every appliance that showed up today."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOLIDAY)


if __name__ == "__main__":
    main()

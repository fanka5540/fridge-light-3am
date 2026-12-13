"""Contest entry for "Your Fridge Light Saw Everything at 3 A.M.".

Rule: entry.txt must be a single line of 1-160 characters, spoken by the
fridge light at 3 a.m. about the leftover being eaten, ending on a turn.
This version: the roommate's labeled pad thai, a Tuesday/Wednesday excuse,
and an ex who moved out in March taking the blame at breakfast.
"""

import os

LINE = "3 a.m.: she's eating her roommate's labeled pad thai, mumbling 'it said Tuesday; it's Wednesday now' — at breakfast she'll blame the ex who moved out in March."
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 160, f"entry must be 1-160 characters, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


def write_entry():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()

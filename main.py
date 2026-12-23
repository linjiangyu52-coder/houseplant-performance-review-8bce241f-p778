"""Your Houseplant Writes Your Performance Review — make.fun entry.

Writes exactly one line to /output/entry.txt: the annual appraisal a
houseplant files about the person who was supposed to keep it alive.
The review scores morale against delivery, the way real appraisal
forms do, and lets the gap between the two carry the verdict.
"""

import os

# Appraisal structure: a genuine strength, a missed target, a verdict.
STRENGTH = (
    "Exceeded expectations in morale: you named me Kevin, sing to me, "
    "and grieve every leaf."
)
MISSED_TARGET = "Missed all watering targets since March."
VERDICT = "I am not a houseplant anymore; I am a memorial with roots."

LINE = " ".join([STRENGTH, MISSED_TARGET, VERDICT])


def validate(line: str) -> str:
    """The gate: UTF-8 text, 1-200 characters, exactly one line."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, limit is 200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    line.encode("utf-8")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(LINE))


if __name__ == "__main__":
    main()
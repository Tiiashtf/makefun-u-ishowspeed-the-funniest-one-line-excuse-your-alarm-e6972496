"""Write one funny line: the alarm clock's excuse for not waking its owner.

The joke puts the clock in its own voice with a concrete grievance --
it was thrown across the room yesterday -- and lands on the twist that
it now lives under the dresser in witness protection, where beeping
would blow its cover.
"""

import os

LINE = (
    "Sorry — since you threw me across the room yesterday, "
    "I'm in witness protection under the dresser, and we don't beep."
)


def main() -> None:
    # Gate guard: the scorer accepts 1-200 characters on a single line.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError(f"line breaks the gate: {len(LINE)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

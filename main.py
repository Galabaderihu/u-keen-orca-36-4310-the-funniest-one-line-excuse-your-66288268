"""The coffee machine's excuse for being slow on Monday.

The machine is not broken; it is carrying a secret. It brewed
Sunday's decaf at 7:04, watched Priya pitch to the CEO on it,
and now it is the only witness in the office. Named owner, hard
time, third person already on stage, consequence already landed.
"""

import os

LINE = (
    "Gary, I brewed Sunday's decaf at 7:04, watched Priya pitch "
    "to the CEO on it, and I'm slow now because I'm the only "
    "one here who knows."
)


def check(line: str) -> None:
    # The gate allows 1..160 characters on a single line.
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    # The machine speaks for itself, to a named owner.
    assert line.startswith("Gary, I brewed")
    # A hard time and a third person who already acted.
    assert "7:04" in line
    assert "Priya pitch to the CEO" in line
    # The excuse lands on the secret, not on a metaphor.
    assert line.endswith("the only one here who knows.")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""Write one believable, funny excuse for missing a 9 AM call.

The line avoids the worn alarm-clock, traffic and oversleeping standards.
It gives a specific, plausible morning mishap and lands its punch on the
exact minute the phone reappeared, with no backstory or explanation.
"""

import os

EXCUSE = (
    "Sorry — my toddler switched my phone to Do Not Disturb, hid it in "
    "a shoe, and proudly returned it at 9:07."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 120
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

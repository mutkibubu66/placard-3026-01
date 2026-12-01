#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single sentence to /output/entry.txt: a deadpan museum wall
card from the year 3026 explaining the 2026 television remote control
to future archaeologists.

Stdlib only, no network. Output directory may be overridden with the
OUTPUT_DIR environment variable (the program/v1 harness uses /output).
"""

import os

LINE = (
    "Remote control, circa 2026: a slab of thirty-seven identical black "
    "buttons, of which a household used exactly four, that allowed one "
    "person to change the channel from the sofa while another, elsewhere "
    "in the house, shouted that they were watching that."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be a single line of 1-280 characters")
    # A placard sentence is exactly one sentence: a single terminal period
    # and no earlier full stop, so a stray period cannot slip in unnoticed.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("LINE must contain exactly one period, at the end")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

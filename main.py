#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to /output/entry.txt.

Deterministic: the same bytes on every run. Stdlib only, no network.
The gate requires 1 to 140 characters of UTF-8 text, not only white space,
so the line is checked against that bound before it is written.
"""

import os

LINE = "My streak app threw a party for my 200th day, then reset me to zero for opening it one minute past midnight."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the 1-140 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""One-Line Ride: a single joke about the crypto trading rollercoaster.

Writes the entry line to /output/entry.txt, creating the directory
if it does not exist yet.
"""

import os

# Revised: the turn from yacht-shopping to dental-plan gratitude is
# the whole ride in one breath, and it lands faster than naming the
# feelings outright.
LINE = (
    "At 3am one green candle had me pricing yachts; by breakfast, "
    "a red one had me grateful for my job's dental plan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

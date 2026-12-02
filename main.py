"""Late Again: Funniest One-Line Excuse.

Writes a single line (under 160 characters) to /output/entry.txt:
a funny excuse for being late to work that reads like something
you would actually say to your boss. Deterministic: every run
writes the exact same bytes.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my smart lock flagged me as a burglar, "
    "so I spent the morning proving to my own front door that I live here."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

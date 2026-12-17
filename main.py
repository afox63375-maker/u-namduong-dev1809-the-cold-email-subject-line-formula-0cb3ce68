"""Write a reusable cold-email subject-line formula and one filled example.

The logic is deliberately plain: address one named person, name their
company, cite a counted operational leak from a recent period, then ask
for only a few minutes to show the fix. The number does the persuading,
so the line needs no hype, praise, or clickbait. Five slots carry all
the personalisation, which keeps the same shape usable for another
recipient, another leak, and another sender.
"""

import os
from pathlib import Path


ENTRY = (
    "Formula: [first name], [company] had [quantified leak] "
    "last [period] — [minutes] min to show the fix?\n"
    "Example: Maya, Northwind Dental had 31 unanswered calls "
    "last month — 10 min to show the fix?"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

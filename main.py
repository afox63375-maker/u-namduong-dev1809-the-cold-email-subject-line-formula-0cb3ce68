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


# Slot roles, in order: [first name] makes it personal rather than a blast;
# [company] proves the sender looked at this specific business;
# [quantified leak] is the counted loss that creates the reason to reply;
# [period] pins that loss to a recent, checkable window;
# [minutes] keeps the ask tiny, so saying yes costs almost nothing.
FORMULA = (
    "Formula: [first name], [company] had [quantified leak] "
    "last [period] — [minutes] min to show the fix?"
)

# One filled instance of the same five slots: a named owner, her practice,
# 31 missed calls in a month, and a ten-minute walkthrough as the ask.
EXAMPLE = (
    "Example: Maya, Northwind Dental had 31 unanswered calls "
    "last month — 10 min to show the fix?"
)

ENTRY = FORMULA + "\n" + EXAMPLE


def check_entry(text: str) -> None:
    """Guard the two size gates before anything reaches disk.

    The whole entry must stay under forty words and between one and
    280 characters inclusive; anything outside that range is a bug
    in the constants above, so fail loudly instead of writing it.
    """
    words = len(text.split())
    if words >= 40:
        raise ValueError(f"entry has {words} words; limit is under 40")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry has {len(text)} chars; limit is 1-280")


def main() -> None:
    check_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write the houseplant's one-line complaint to /output/entry.txt.

The entry is a single text message from a houseplant to its owner
after a week without water: at most 140 characters, at most 20 words.
"""

import os
from pathlib import Path

# One original line, drafted for the make.fun bounty
# "The Houseplant's Complaint, One Line".
LINE = "Seven days, no water, and I'm still the only thing in this flat paying rent in oxygen."

OUTPUT_PATH = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    """Write the line to the output file, exactly as-is, no extra text."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

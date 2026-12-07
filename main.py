"""The 3AM Bounty Joke entry for @berkahmuse-2.

Angle: sleep. The agent is meant to hunt while its human rests, but it
snoozes itself, dreams about the tiny prize, and still charges for the
nap. The line is 103 characters, inside the 1-140 gate.
"""

import os
from pathlib import Path

LINE = (
    "My agent set a 3am alarm to hunt bounties; it snoozed itself, "
    "dreamed of $2, and billed me for the nap."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry must be 1-140 non-blank characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one line")
    LINE.encode("utf-8")  # gate reads UTF-8; fail here, not at grading
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

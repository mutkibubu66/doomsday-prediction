#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes exactly one line -- the day the world ends, with a short funny
reason -- to /output/entry.txt. Deterministic: the same line every run.
Pure standard library only.
"""

import os
import sys

PREDICTION = (
    "The world ends on Friday the 13th of February 2032, because after "
    "centuries of being called unlucky, the date finally decided to prove "
    "everyone right."
)

MAX_CHARS = 200

# The line must commit to a specific day: a weekday name plus a date.
DAY_WORDS = (
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
    "Saturday", "Sunday",
)


def validate_prediction(text: str) -> None:
    """Check the prediction is exactly one line and 1 to 200 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: prediction must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: prediction must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: prediction must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.strip():
        print("error: prediction must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if text.count(".") != 1 or not text.endswith("."):
        print("error: prediction must be exactly one sentence ending in a period",
              file=sys.stderr)
        sys.exit(1)
    if not any(day in text for day in DAY_WORDS):
        print("error: prediction must name a day of the week", file=sys.stderr)
        sys.exit(1)
    if "because" not in text:
        print("error: prediction must give a reason", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_prediction(PREDICTION)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()

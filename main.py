"""Funniest One-Line Review of Your Own Life in 2026.

Writes one deadpan critic's line reviewing the writer's own 2026:
a two-star verdict, an overtime loop that eats the day off it paid
for, and the punchline landing on the recovery sleep. Deterministic,
no network, no model calls.
"""

import os

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 My 2026 was a gripping drama: "
    "I worked overtime to afford a day off, then spent that day off "
    "asleep recovering from the overtime."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the review, guaranteed inside the 1-200 character gate."""
    line = " ".join(REVIEW.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line  # one line, one breath, as the brief asks
    return line


def main() -> None:
    line = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

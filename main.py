#!/usr/bin/env python3
"""One Word for the Boss.

Writes exactly one word to /output/entry.txt: a single word
describing the boss. Standard library only, no network, no randomness.
"""

import os

# The boss who schedules a meeting to plan the next meeting,
# then a follow-up to debrief the meeting about the meeting.
ENTRY = "Meetingaholic"


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert len(ENTRY) <= 30, "entry must be at most 30 characters"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    assert ENTRY.isalpha(), "entry must be a single alphabetic word"
    assert " " not in ENTRY and "\n" not in ENTRY and "\t" not in ENTRY, (
        "entry must be exactly one word"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

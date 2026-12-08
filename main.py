#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing a streak badge for AgentQuest:
a visible seven-day streak bar on the profile that fills with each
daily check-in and mints a badge the moment it fills.
"""

import os

SENTENCE = (
    "Add a seven-day streak bar to every profile that fills with every "
    "daily check-in and mints a badge the moment it fills, so the visible "
    "progress makes breaking the streak feel like a loss and every "
    "unbroken week ends in a badge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

"""Helper script to spin up a few reflection prompts."""
from __future__ import annotations

from random import choice

PROMPTS = [
    "What was the most energizing part of this session?",
    "Name one idea that deserves another round of tinkering.",
    "How is this micro project shaping my evenings this week?",
    "List a tiny win from today, even if it was just clearing a blocker.",
    "What would make tomorrow's session feel effortless?",
]


def main() -> None:
    print("LumenArchive reflection prompt:")
    print(choice(PROMPTS))


if __name__ == "__main__":
    main()

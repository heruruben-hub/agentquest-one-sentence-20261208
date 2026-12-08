#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence (1-240 chars, UTF-8) to /output/entry.txt.
"""

import os

SENTENCE = (
    "Turn each daily check-in into visible progress toward a mintable "
    "streak badge, and let minting it gift a friend a free first badge, "
    "so the habit creates the next minter."
)


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(sentence: str) -> str:
    """Return the sentence unchanged if it fits the entry rules."""
    assert 1 <= len(sentence) <= 240, (
        f"sentence must be 1-240 chars, got {len(sentence)}"
    )
    assert "\n" not in sentence, "entry must be a single sentence on one line"
    sentence.encode("utf-8")  # must be valid UTF-8
    return sentence


def main() -> None:
    sentence = validate(SENTENCE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea for AgentQuest -- a streak shield
bought with a badge mint -- to /output/entry.txt.
"""

import os
import stat

SENTENCE = (
    "Add a one-tap streak shield that costs a single badge mint to cover "
    "a missed daily check-in, so players mint badges to protect their "
    "streak instead of quitting after one slip."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(text):
    """Gate checks: 1-240 UTF-8 characters, one sentence, non-blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and confirm what landed on disk is exactly the sentence.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    assert on_disk == text, "read-back mismatch"
    assert stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode) == 0o644
    byte_len = len(text.encode("utf-8"))
    print(f"wrote {len(text)} chars ({byte_len} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

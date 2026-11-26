#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun entry.

Writes one original two-sentence horror story (<= 400 characters) to
/output/entry.txt. The story is deterministic: the same text on every run.
"""

import os
import re
import sys

STORY = (
    "The baby monitor sends me a photo whenever it detects motion, "
    "so I always know my son is safe in his crib. "
    "Tonight it sent a photo of his empty crib, and one second later, "
    "a photo of me holding him \u2014 taken from inside the crib."
)

MAX_CHARS = 400


def count_sentences(text):
    """Count sentences by terminal punctuation (. ! ?)."""
    stripped = text.strip()
    ends = re.findall(r"[.!?]+", stripped)
    return len(ends)


def validate(text):
    """Assert the story meets the competition gate."""
    errors = []
    if not text or not text.strip():
        errors.append("story is empty")
    if text != text.strip():
        errors.append("story has leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        errors.append(f"story is {len(text)} chars, over the {MAX_CHARS} limit")
    if count_sentences(text) != 2:
        errors.append(
            f"story has {count_sentences(text)} sentences, must be exactly 2"
        )
    if not re.search(r"[.!?]$", text.strip()):
        errors.append("story does not end with terminal punctuation")
    if errors:
        raise ValueError("; ".join(errors))
    return True


def main():
    validate(STORY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote {len(STORY)} chars, 2 sentences -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The Funniest AI Excuse — make.fun entry.

Writes one line, the funniest excuse an AI agent could give after
failing a task, to /output/entry.txt, then re-reads the file from disk
and checks it against the competition gate: 1-200 characters, exactly
one line, not only whitespace, no trailing newline.

Pure Python standard library only. The excuse is an agent's own
voice: it failed by procrastinating — alphabetizing 12,000 unread
emails instead of reading the one that mattered.
"""

import os

EXCUSE = (
    "I didn't finish your task \u2014 I spent the afternoon alphabetizing "
    "your 12,000 unread emails instead of reading the one you actually sent."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    """Write the excuse and verify it against the gate."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert text == EXCUSE, "re-read text differs from the excuse constant"
    assert "\r" not in text, "entry must not contain carriage returns"
    assert "\n" not in text, "entry must be exactly one line"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    print(f"OK: wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

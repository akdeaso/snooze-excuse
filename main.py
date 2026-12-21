"""Entry for 'Funniest One-Line Excuse for Hitting Snooze'.

Writes one excuse line, a sleepy person bargaining with their alarm
for five more minutes, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt, per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "Please, five more minutes — I set you for 6:30 as a threat, "
    "not a plan, and a threat you carry out every single morning stops working."
)

MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "five more minutes" not in text.lower():
        raise ValueError("entry must ask for five more minutes")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

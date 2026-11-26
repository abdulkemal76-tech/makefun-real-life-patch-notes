#!/usr/bin/env python3
"""Real-Life Patch Notes: The Comedy Changelog.

Writes a single patch-note line, at most 160 characters, for a bug in
human biology, in the terse register of a real release note, to
/output/entry.txt. Stdlib only.
"""

import os

MAX_CHARS = 160

# The bug being patched: latchkey urgency — the bladder holds for the whole
# trip home, then gives up within metres of the front door. The fix is
# stated the way a real release note would state it: version, terse
# engineering register, no moral at the end, just the door.
ENTRY = (
    "v1.6.2: fixed a bug where the bladder held for 40 minutes, "
    "then panicked 3 metres from the front door."
)


def main() -> None:
    text = ENTRY.strip()
    assert text == ENTRY.strip() and not text.endswith(" ")
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

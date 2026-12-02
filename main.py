#!/usr/bin/env python3
"""Warning label for the box of a human being.

Writes one line of plain text (at most 25 words) to
$MAKEFUN_OUTPUT_DIR/entry.txt, as the bounty requires.
"""
import os

LABEL = "WARNING: This human will apologize to a chair it walked into, then blame the chair for moving."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
# Gate check: the bounty requires 1-180 chars, one line, at most 25 words.
assert 1 <= len(LABEL) <= 180, "label must be 1-180 chars"
assert len(LABEL.split()) <= 25, "label must be at most 25 words"
assert "\n" not in LABEL, "label must be a single line"
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LABEL + "\n")
print(LABEL)

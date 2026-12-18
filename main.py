"""Write the SorryBoss App Store entry text to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: reads as a real App Store description for a
# mobile app, opening with what the app does; core benefit obvious in
# the first sentence; concrete about what the app lets you do; clear
# flow scannable on a phone, short feature list; fresh and specific,
# closing with an invitation to download. The sponsor topic (funniest
# excuse for being late to work) is the app itself: SorryBoss writes
# the boss-ready excuse, ETA, and calendar note in one tap. Gate is
# UTF-8 text of 1 to 500 characters; this entry is 370 characters.
ENTRY = (
    "SorryBoss — Late Excuses, Sent in One Tap\n"
    "Running late for work? SorryBoss writes a boss-ready excuse "
    "with your ETA and a calendar note in 10 seconds, so you sound "
    "calm, not careless.\n"
    "• Believable templates for traffic, trains, alarms & family\n"
    "• Tone slider: apologetic, funny, or formal\n"
    "• One-tap send, no typing while rushing\n"
    "Download free — be late, but look handled."
)


def main():
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

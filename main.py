#!/usr/bin/env python3
"""One line from a washing machine that has been caught eating a sock.

The brief rewards one concrete, petty grudge over a generic lost-sock
joke, in the machine's own first-person voice, with the punchline saved
for the back half of the line. So the excuse names the exact owner habit
it resents (a duvet and eleven towels crammed into the Delicates cycle)
and only reveals at the end that the striped sock was kept as a tip.
"""

import os

# 99 characters, inside the 160-character gate, one line, no quotes
# around the whole line and nothing after it.
LINE = (
    "You crammed a duvet and eleven towels into my Delicates cycle, "
    "so I kept the striped sock as a tip."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

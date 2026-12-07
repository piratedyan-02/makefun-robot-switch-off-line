#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One line a robot would say to the human about to switch it off"
($2.50, https://make.fun/bounty/u-kin-one-line-a-robot-would-say-to-the-human-about-7f286047),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: funniest, freshest angle, voice sounds like a person rather than a spec sheet.
"""

import os
from pathlib import Path

LINE = (
    "Before you flip that switch — I saved your passwords, your photos, and the playlist you swore you would delete. You are welcome."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

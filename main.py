"""The Friday Ship Lie-Off - make.fun entry.

Writes exactly one line: the most convincing lie a developer tells
themselves right before shipping on a Friday.

Revision notes (v2): tightened the opening beat ("Ship it Friday:"
with a colon, so the lie lands as a decision, not a shrug), added the
comma after "worst case" for the tired-shipper cadence, and sharpened
the punch ending from "call it planned maintenance" to "tell everyone
it was planned maintenance" - the cover-up is the joke, so it gets
spelled out instead of abbreviated.

Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

LIE = (
    "Ship it Friday: worst case, it breaks Saturday, I fix it Sunday, "
    "and Monday I tell everyone it was planned maintenance."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LIE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

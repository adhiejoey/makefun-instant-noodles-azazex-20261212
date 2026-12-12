#!/usr/bin/env python3
"""One-line Yelp review, in the voice of a pack of instant noodles."""

import os
from pathlib import Path

LINE = (
    "2 stars \u2014 fourth boil since Monday, 2:17am, eaten from the pan "
    "in his socks so his roommate won't hear; I'm not supper, I'm the "
    "only one he still says goodnight to."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

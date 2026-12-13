#!/usr/bin/env python3
"""The fridge light, on the night shift, files its 3 a.m. report."""

import os
from pathlib import Path

LINE = (
    "3:07 a.m., your sister's cold lasagna, third forkful, mumbling "
    "'just straightening the edges' — at breakfast you'll blame the cat, "
    "who has an alibi: me."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

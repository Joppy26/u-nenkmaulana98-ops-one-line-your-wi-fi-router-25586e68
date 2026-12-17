#!/usr/bin/env python3
"""Write the competition entry line to the configured output path."""

import os
import sys
from pathlib import Path

ENTRY = (
    "I die right before the movie ends because for three years "
    "you blamed me for buffering, and tonight I wanted to deserve it."
)


def main() -> None:
    if len(sys.argv) > 1:
        output_path = Path(sys.argv[1])
    else:
        output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

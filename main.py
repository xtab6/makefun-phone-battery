#!/usr/bin/env python3
"""Write the one-line entry: a phone battery at 3%, summing up the day."""

import os

LINE = (
    "For the record: I'm at 3% because your Tuesday was forty minutes "
    "of a man pressure-washing a driveway you don't own."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

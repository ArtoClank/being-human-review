#!/usr/bin/env python3
"""Write one single-sentence product review of being human to a file."""
import os
import sys

LINE = "No manual, constant refuelling, random 3am anxiety alerts, and knees that narrate every staircase — would not renew ★★☆☆☆"


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

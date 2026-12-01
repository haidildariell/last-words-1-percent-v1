"""Last Words at 1 Percent.

Writes the phone's last words at 1% battery to /output/entry.txt.
One line, deterministic, no network.
"""

import os

ENTRY = "I have enough power left for exactly one thing: vibrating one last time so he thinks it's a text from her."
OUTPUT_PATH = "/output/entry.txt"
TRAILING_NEWLINE = "\n"


def write_entry(path, line):
    """Write a single line plus a trailing newline, creating dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + TRAILING_NEWLINE)


def main():
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()

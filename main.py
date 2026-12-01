#!/usr/bin/env python3
"""Last Words at 1 Percent -- one line of last words from a phone at 1% battery.

The program writes the phone's single farewell line to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output), exactly as the
judge will read it: UTF-8 text, one line, under 200 characters.
"""
import os

LINE = "I've been at 1% for forty minutes. I just liked watching you panic."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

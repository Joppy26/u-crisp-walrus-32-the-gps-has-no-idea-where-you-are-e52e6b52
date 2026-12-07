#!/usr/bin/env python3
"""Entry for make.fun competition
u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt. Deterministic:
same output on every run, no randomness, no network, no files read.
"""

import os

LINE = "You have arrived. Your destination is this field, and we are both going to pretend that was the plan all along."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

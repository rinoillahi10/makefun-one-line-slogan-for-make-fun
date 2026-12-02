#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt when run.
"""

import os


def build_slogan() -> str:
    """Compose the final slogan line from its punchy beats."""
    beats = ["Build.", "Battle.", "Bank USDC.", "make.fun."]
    return " ".join(beats)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_slogan() + "\n")


if __name__ == "__main__":
    main()

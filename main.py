#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt when run.
"""

import os

SLOGAN = "Build. Compete. Win USDC. make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()

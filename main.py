"""The GPS Has No Idea Where You Are — make.fun entry.

Writes one line of GPS dialogue to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

import os

LINE = "I have asked the satellites for help. They are also lost, but they sound very confident about it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

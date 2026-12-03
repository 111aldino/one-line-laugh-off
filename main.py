#!/usr/bin/env python3
"""The One-Line Laugh-Off entry: write one original line to /output/entry.txt."""
import os

LINE = "I water my plant every Sunday; it still stares at me like I'm the drought."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

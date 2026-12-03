#!/usr/bin/env python3
"""Gate test: /output/entry.txt must be UTF-8, 1-200 chars, not whitespace-only."""
import subprocess
import sys

EXPECTED = "I water my plant every Sunday; it still stares at me like I'm the drought."


def main() -> int:
    subprocess.run([sys.executable, "main.py"], check=True)
    data = open("/output/entry.txt", "rb").read()
    text = data.decode("utf-8")  # raises if not valid UTF-8
    assert 1 <= len(text) <= 200, f"length {len(text)} out of 1-200"
    assert text.strip(), "entry is whitespace-only"
    assert "\n" not in text, "entry must be a single line"
    assert text == EXPECTED, f"unexpected text: {text!r}"
    print(f"PASS: {len(text)} chars, {len(data)} bytes, valid UTF-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

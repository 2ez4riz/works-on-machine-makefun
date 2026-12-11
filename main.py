#!/usr/bin/env python3
"""It Works on My Machine — one-line excuse entry.

Writes the excuse to /output/entry.txt, falling back to a local
entry.txt when /output is not writable (e.g. a plain local run).
"""

import os

EXCUSE = (
    "It works on my machine. Production just lacks my 14 undocumented "
    "env vars, the cache I warmed by hand, and the timezone where the "
    "bug is legally not a bug."
)

LIMIT = 200  # gate: 1-200 characters, one line


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= LIMIT, len(text)
    assert "\n" not in text
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    with open(target, encoding="utf-8") as fh:
        assert fh.read() == text
    print(text)


if __name__ == "__main__":
    main()

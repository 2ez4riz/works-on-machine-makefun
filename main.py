"""It Works on My Machine: One Line Excuse.

Writes the entry's one line to /output/entry.txt.
Deterministic: the same fixed line on every run, stdlib only.
The line is 155 characters, inside the gate's 1-200 limit.
"""

LINE = (
    "It works on my machine. Production just lacks my 14 undocumented "
    "env vars, the cache I warmed by hand, and the timezone where "
    "the bug is legally not a bug."
)

MAX_CHARS = 200


def _check_gate(text: str, where: str) -> None:
    """Apply the sealed scorer's gate: UTF-8 text of 1-200 characters,
    not only white space, exactly one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"{where}: line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError(f"{where}: line must not be blank or only whitespace")
    if text.strip() != text:
        raise ValueError(f"{where}: line must not be padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError(f"{where}: entry must be exactly one line")


def main() -> None:
    import os

    _check_gate(LINE, "LINE")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the line")
    _check_gate(written, "entry.txt")


if __name__ == "__main__":
    main()

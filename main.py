"""Entry for "It Works on My Machine: One Line Excuse".

Writes the one-line excuse to /output/entry.txt (UTF-8).
"""

import os

ENTRY = (
    "It worked because I clicked Pay once, slowly, like a monk; "
    "at 4:58 p.m. the PM double-clicked in front of Finance and made 47 invoices."
)


def main() -> None:
    # Gate: 1-200 characters, UTF-8, not only whitespace, exactly one line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk is byte-identical to ENTRY.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == ENTRY.encode("utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one short text message to the boss after waking up two hours
late. The line was picked from ten drafted candidates after two
critique rounds: stock-alarm jokes were cut for originality, and the
winner keeps the explicit two hours, a specific believable detail
(pancakes), a quotable punchline, and flustered short fragments.
"""

import os
from pathlib import Path

TEXT = (
    "Boss, sorry \u2014 woke up two hours late thinking it was Sunday. "
    "Made pancakes. Then remembered capitalism. Sprinting in."
)

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 180


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    words = TEXT.split()
    assert len(words) <= MAX_WORDS, f"too many words: {len(words)}"
    assert MIN_CHARS <= len(TEXT) <= MAX_CHARS, f"bad length: {len(TEXT)}"
    assert TEXT.strip(), "text must not be only whitespace"
    # One-line gate: no newlines, no double spaces, no edge padding,
    # so the written file is exactly the single message line.
    assert "\n" not in TEXT and "\r" not in TEXT, "text must be one line"
    assert "  " not in TEXT, "text must not contain double spaces"
    assert TEXT == TEXT.strip(), "text must not have leading/trailing space"
    # Must encode cleanly as UTF-8 for the gate.
    TEXT.encode("utf-8")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")

    readback = path.read_text(encoding="utf-8")
    assert readback == TEXT, "readback mismatch"
    print(f"wrote {path}: {len(words)} words, {len(TEXT)} chars")
    print(readback)


if __name__ == "__main__":
    main()

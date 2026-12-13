#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick entry."""

import os
from pathlib import Path

LINE = (
    "Mom's tomato-egg noodles: fry tomatoes 2 minutes past polite, "
    "pinch of sugar, then hiss smoking scallion oil over the bowl — "
    "nobody stirs before the first homesick sniff."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")

    # Read-back validation.
    raw = output_path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n"), "entry.txt must end with a newline"
    assert not text.endswith("\n\n"), "entry.txt must have exactly one trailing newline"
    body = text[:-1]
    assert "\n" not in body and "\r" not in body, "entry must be a single line"
    assert 1 <= len(body) <= 200, f"entry must be 1-200 characters, got {len(body)}"
    assert body == LINE, "read-back does not match LINE"
    print(f"OK {len(body)} chars: {body}")


if __name__ == "__main__":
    main()

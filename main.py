#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of the home office to out/entry.txt.
"""

from pathlib import Path

ENTRY = "One star. My human took my chair, my sunbeam, my lap \u2014 for 'video calls'. I sat on his keyboard. He called it sabotage."


def validate_entry(text: str) -> str:
    """Enforce the competition gate: one review, 1-130 chars."""
    entry = text.strip()
    if entry != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not entry:
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 130:
        raise ValueError(f"entry must be 1-130 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main() -> int:
    entry = validate_entry(ENTRY)
    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    tmp_path = out_path.with_suffix(".tmp")
    tmp_path.write_text(entry + "\n", encoding="utf-8")
    tmp_path.replace(out_path)
    print(f"wrote {out_path} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

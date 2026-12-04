"""One-Star Review, Written by the Cat.

Writes the cat's one-star review to entry.txt.

Output directory: the grader runs this script with cwd `/` on a
read-only filesystem and sets MAKEFUN_OUTPUT_DIR to a writable
directory (e.g. /output), so the review MUST be written there when
the variable is set. Only when it is unset (a local run) do we fall
back to an `out/` directory next to this script -- never to a path
relative to the working directory.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "One star. My human took my chair, my sunbeam, my lap — for "
    "'video calls'. I sat on his keyboard. He called it sabotage."
)


def validate_entry(review: str) -> None:
    """Enforce the competition gate: one line, 1-130 chars."""
    if not review or review != review.strip():
        raise ValueError("review must be non-blank with no leading/trailing whitespace")
    if any(ord(ch) < 32 for ch in review):
        raise ValueError("review must not contain control characters")
    if "\n" in review:
        raise ValueError("review must be a single line")
    if not 1 <= len(review) <= 130:
        raise ValueError(f"review must be 1-130 chars, got {len(review)}")


def output_dir() -> Path:
    """Directory for entry.txt: $MAKEFUN_OUTPUT_DIR, else out/ by the script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "out"


def main() -> int:
    validate_entry(REVIEW)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    # Atomic write: a partial write can never leave a corrupt entry file.
    # The file ends with a trailing newline: 119 chars + newline = 120.
    tmp = target.with_suffix(".tmp")
    tmp.write_text(REVIEW + "\n", encoding="utf-8")
    os.replace(tmp, target)
    # Read-back check: the file the grader reads must be exactly the review.
    if target.read_text(encoding="utf-8") != REVIEW + "\n":
        print(f"error: {target} does not match the review", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(REVIEW) + 1} chars incl. newline)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

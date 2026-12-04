"""One-Star Review, Written by the Cat.

A tiny program that writes a single one-star review, filed by a house cat
against its owner's work-from-home setup, to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise ./out
(so the harness can point it at /output). The review itself is a fixed
string composed for this competition -- the cat's three stolen territories
(chair, sunbeam, lap) taken for video calls, its revenge (sitting on the
keyboard), and the owner's verdict on that revenge (sabotage). 119
characters, inside the gate's 1-130.
"""

import os
import sys

REVIEW = (
    "One star. My human took my chair, my sunbeam, my lap \u2014 for "
    "'video calls'. I sat on his keyboard. He called it sabotage."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(f"wrote {path} ({len(REVIEW)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

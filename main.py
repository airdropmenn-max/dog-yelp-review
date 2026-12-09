"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short Yelp review, written by a dog about the vet,
to /output/entry.txt. Standard library only, no network, no
input files: the review is a fixed string, so every run produces
byte-identical output.
"""

import os
from pathlib import Path

REVIEW = (
    "The vet poked my butt, smelled like other dogs, "
    "and gave me a treat after. Five stars \u2014 the only place "
    "betrayal tastes like chicken."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry is exactly the review, 1-200 chars.
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()

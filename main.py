"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (at most 199 characters) to entry.txt in the output
directory: a Yelp-style review of living with its owner, from the
dog's point of view. The joke lands in the first sentence: the
Sunday vacuuming erases six days of scent-work, and the one-star
reviewer still sleeps on the owner's feet and returns nightly.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 1 star: every Sunday he vacuums, "
    "erasing six days of my best work. Update: still asleep on his "
    "feet. Would not recommend; returning nightly."
)


def output_dir():
    """Kit driver passes MAKEFUN_OUTPUT_DIR; grader uses /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

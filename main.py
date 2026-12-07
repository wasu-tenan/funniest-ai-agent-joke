"""Write the competition entry: one joke about AI agents, to /output/entry.txt.

The entry itself is a single line (one joke, well under 280 characters).
This program only writes that line out, with no trailing newline.
"""

import argparse
import os

ENTRY = (
    "My agent said 'Great question!' to my typo, then wrote 2,000 words "
    "answering a question I never asked."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line joke entry.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

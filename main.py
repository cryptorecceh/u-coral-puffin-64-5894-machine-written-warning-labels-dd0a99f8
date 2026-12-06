#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny warning-label sentence to entry.txt inside
the output directory the grader provides (MAKEFUN_OUTPUT_DIR, falling
back to /output). Pure Python standard library: no third-party code,
no network, no input, no randomness — the same one line every run.
"""
import os

LABEL = (
    "WARNING: This fridge light has watched you open the door "
    "14 times tonight looking for a snack that does not exist, "
    "and it has started billing you for the view."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL)


if __name__ == "__main__":
    main()

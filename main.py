#!/usr/bin/env python3
"""Write one short breakfast idea: one egg, one smart upgrade."""

import os


ENTRY = (
    "Fry one egg in a spoonful of chili crisp until edges lace crisp "
    "and yolk stays jammy; spoon the spicy oil over top. "
    "Crunchy, rich, fiery—done in three minutes."
)


def output_dir():
    """Return the harness output directory, with the documented fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # Normalize whitespace so repeated runs are byte-identical.
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()

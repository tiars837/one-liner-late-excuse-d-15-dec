#!/usr/bin/env python3
"""Write the one-line late excuse entry to /output/entry.txt."""

import os
import shutil

ENTRY = (
    "Sorry I'm late — a toddler hid my left shoe in the freezer, "
    "and I had to pay one juice box to get it back."
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_contents(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 160
    assert written.strip()
    assert "\n" not in written


if __name__ == "__main__":
    main()

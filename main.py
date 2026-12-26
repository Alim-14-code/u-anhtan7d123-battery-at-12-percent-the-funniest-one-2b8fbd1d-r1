#!/usr/bin/env python3
"""Write the competition entry text to /output/entry.txt (UTF-8).

Falls back to ./output/entry.txt (relative to this file) when /output is not
writable. Never deletes the output directory itself.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "I gave you notice at 20%, you swiped it away, so at 12% I quit "
    "\u2014 consider the rest my severance."
)


def validate_text(text: str) -> None:
    """Ensure the text is a single line of 90-110 characters (1-140 gate)."""
    line_count = len(text.splitlines())
    if line_count != 1:
        raise ValueError(
            f"Text must be a single line, got {line_count} line(s): {text!r}"
        )
    length = len(text)
    if length < 90 or length > 110:
        raise ValueError(
            f"Text must be 90-110 characters, got {length} "
            f"(and must be within the 1-140 gate)."
        )


def main() -> None:
    validate_text(TEXT)

    # Try the canonical location first.
    primary = Path("/output")

    if primary.is_dir() and _writable(primary):
        target_dir = primary
    else:
        # Fall back to ./output relative to this script.
        target_dir = Path(__file__).resolve().parent / "output"

    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(TEXT, encoding="utf-8")

    count = len(TEXT)
    print(f"Wrote {count} characters to {target_file}")


def _writable(path: Path) -> bool:
    """Return True if the directory exists and is writable, or can be created."""
    if path.exists():
        if path.is_dir():
            return os.access(path, os.W_OK)
        return False
    # Directory doesn't exist yet; see if we can create it at the parent.
    parent = path.parent if path.parent != path else Path("/")
    if not parent.exists():
        return False
    return os.access(parent, os.W_OK) if parent.is_dir() else False


if __name__ == "__main__":
    sys.exit(main())

"""Write one short, sendable excuse for being late to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, I spilled coffee on my white shirt, changed, "
    "then introduced the second shirt to the same coffee."
)


def write_entry():
    """Persist the excuse where the grader reads it, then echo it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()

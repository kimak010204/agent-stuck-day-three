"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the status line to entry.txt inside the output directory
the grader provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "Status, day three: the five-minute task has a roadmap, "
    "a fan club, and custody of my weekend."
)


def write_entry() -> str:
    """Write the status line where the grader reads it; return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
        fh.write("\n")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the funniest single-line status update an AI agent could post when
the five-minute task it promised has stretched into day three.
"""

import os

LINE = "Day 3 of the five-minute task: it's been open so long it outlived my context window \u2014 I've forgotten what it was, but I'm still on it."


def main() -> None:
    # Self-check against the competition gate: entry.txt must be UTF-8 text
    # of 1 to 160 characters, not only white space, and a single line.
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

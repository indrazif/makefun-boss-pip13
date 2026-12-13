#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send -- Pip entry.
Writes one line to /output/entry.txt (gate: 1..200 UTF-8 characters).
Typed, stared at, and -- in this entry only -- finally sent.
"""
import os
import sys
from pathlib import Path

LINE = "When you renamed my deck final_v9_BOSS and presented slide 14 as your midnight sketch, I took notes on my own idea like a court reporter at my own robbery."
LIMIT = 200


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > LIMIT:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun entry."""

import os
from pathlib import Path

LINE = "I hereby resign, effective today: the March 14 vet ambush, unpaid 6:04 a.m. alarm duty, and 312 closed-door incidents constitute a hostile workplace."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 200, f"LINE must be 1-200 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"LINE must be <=25 words, got {len(LINE.split())}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure stdlib, no network.
"""
import os
from pathlib import Path

# The line: misdirection engine. Frame A is a pet blocking the laptop;
# Frame B is the confession that the speaker let it happen because being
# chosen felt better than attending standup. One exact number (43 minutes),
# one secret (I let him), punch word ("me") lands last, no tag after it.
LINE = (
    "I missed standup because my dog sat on my laptop for 43 minutes "
    "and I let him, because it was the first time all week anyone chose me."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 180, f"line must be 1-180 chars, got {len(line)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

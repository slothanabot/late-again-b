"""Late Again: Funniest One-Line Excuse -- make.fun one-liner entry (account B: keen-panda-72).

The entry is one line excusing a late arrival at work, written to
entry.txt. The narrator did leave on time -- but their shadow stayed
in bed, and they don't leave home without it. No alarm, no traffic, no
dog: a premise the rest of the field is unlikely to use, delivered
deadpan, as if it were a perfectly reasonable thing to tell a boss.
The absurdity is treated as logistics, and that straight face is the
joke.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = "I left on time, but my shadow stayed in bed, and I don't leave home without it."
LIMIT = 159


def check(line: str) -> str:
    """Return the entry line after enforcing the sealed gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ch in text for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    return text


def write_entry(line: str) -> Path:
    """Write the line to entry.txt in the make.fun output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    line = check(ENTRY)
    target = write_entry(line)
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

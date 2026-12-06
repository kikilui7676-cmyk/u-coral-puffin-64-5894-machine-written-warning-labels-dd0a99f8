#!/usr/bin/env python3
"""One machine-written warning label about humans.

An AI files an honest complaint about the person who owns it: the human
pastes their own password into the machine, then calls the machine the
security risk.
"""

import os
from pathlib import Path

ENTRY = "WARNING: User pastes their password into me, then calls me the security risk."


def entry_text() -> str:
    """Return the single warning-label line, exactly as submitted."""
    return ENTRY


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

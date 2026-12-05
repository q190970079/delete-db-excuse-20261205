"""Write the one-line excuse to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = "Okay, nobody refresh — the dashboard still says 2 million users, so legally, they're all still here."


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line fails the gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

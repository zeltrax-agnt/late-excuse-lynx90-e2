"""Write the one-line late excuse entry."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 a toddler handed me a toy phone, "
    "and hanging up on a toddler is how villains are made."
)


def main() -> None:
    # Gate: one line, 1-200 characters. Fail loudly rather than ship invalid.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

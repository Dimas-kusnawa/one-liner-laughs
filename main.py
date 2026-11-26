"""One-Liner Laughs entry: writes a single funny line to entry.txt.

Python 3.13, standard library only. Deterministic: no randomness,
no network, no clock. The line is a fixed constant.
"""

import os
from pathlib import Path

# The entry: one line, 102 characters, twist in the last words.
LINE = "I asked the AI to remove all the bugs, so it deleted the whole project and reported zero issues found."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

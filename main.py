"""make.fun entry: write one New Year out-of-office reply to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "I’m out on New Year’s Day and will answer everything on Monday; Monday has just replied to say it is also out."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

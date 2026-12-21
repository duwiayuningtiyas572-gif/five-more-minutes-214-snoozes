"""Write one sleepy excuse for hitting snooze to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Five more minutes, please: after 214 snoozes, my wife treats you "
    "as a test, and if I get up on your first ring she'll know I always could."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

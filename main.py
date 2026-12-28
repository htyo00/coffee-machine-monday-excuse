# SPDX-License-Identifier: MIT
"""Write the coffee machine's Monday excuse to the kit output path."""

from pathlib import Path

LINE = "I'm slow: my grinder counts each bean aloud since you called my finest Monday cup 'fine.'"


def main() -> None:
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

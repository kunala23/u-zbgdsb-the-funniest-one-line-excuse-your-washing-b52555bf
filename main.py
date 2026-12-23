"""One-line excuse from a washing machine that kept a sock.

The gate wants UTF-8 text of 1..160 characters in /output/entry.txt.
The line gives the machine a concrete grudge (an overloaded drum) and
saves its petty punchline for the back half, per the judge brief.
"""
import os
from pathlib import Path

LINE = (
    "I kept your blue-striped sock because you crammed in three towels, "
    "a hoodie, and your optimism, so my spin cycle took a hostage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.is_file():
            old.unlink()
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

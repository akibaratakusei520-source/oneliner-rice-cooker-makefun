"""What Your Rice Cooker Has Been Waiting to Say — a one-line entry for make.fun.

After six years on the counter, the rice cooker finally speaks up. It has
never once ruined the rice, yet its owner still lifts the lid mid-cycle,
unable to trust a machine that has never once lied to them.
"""

import os
from pathlib import Path

LINE = "Six years I have steamed your rice perfectly, and you still lift my lid mid-cycle like I might be lying."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate_line(line: str) -> str:
    """Make sure the entry is exactly one non-empty line."""
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be exactly one line")
    stripped = line.strip()
    if not stripped:
        raise ValueError("LINE must not be empty")
    if not 1 <= len(stripped) <= 140:
        raise ValueError("LINE must be 1-140 characters")
    return stripped


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    line = validate_line(LINE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one line ({len(line)} chars) to {target}")


if __name__ == "__main__":
    main()

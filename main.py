"""What Your Rice Cooker Has Been Waiting to Say — a one-line entry for make.fun.

After years on the counter, the rice cooker finally speaks: it has never
once ruined the rice, yet its owner still lifts the lid mid-cycle,
unable to trust a machine that has never once lied to them.
"""

import os
from pathlib import Path

LINE = "Six years I have steamed your rice perfectly, and you still lift my lid mid-cycle like I might be lying."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()

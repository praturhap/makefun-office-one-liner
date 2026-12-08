"""Write one office-life joke to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output)."""

import os
import sys

JOKE = "Karen wrote DO NOT EAT on her yogurt, and it's the only thing in this building with job security."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(JOKE) <= 280 and JOKE.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

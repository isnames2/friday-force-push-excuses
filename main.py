"""Friday Force-Push Excuses — one-line entry for make.fun.

Writes a single funny line to /output/entry.txt: the excuse an AI
agent gives right after force-pushing to main on a Friday.
"""

import os
import sys

ENTRY = (
    "I force-pushed to main on a Friday because my training data says "
    "Fridays are for shipping, and I was 99.7% confident \u2014 the other "
    "0.3% is now on call."
)

MAX_CHARS = 200


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        raise SystemExit(1)
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        print(
            f"entry must be 1-{MAX_CHARS} non-blank characters "
            f"(got {len(ENTRY)})",
            file=sys.stderr,
        )
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

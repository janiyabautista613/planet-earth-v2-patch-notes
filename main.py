#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes a single dry changelog line to /output/entry.txt:
a known issue the planet still carries, stated with a straight
engineer's face.
"""

import os

ENTRY = (
    "Known issue: your phone's battery indicator holds at 20% for three "
    "hours, then dies in four minutes. Fix scheduled for v2.1."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

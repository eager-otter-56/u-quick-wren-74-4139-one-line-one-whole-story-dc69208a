#!/usr/bin/env python3
"""One Line, One Whole Story — writes the winning one-line story to entry.txt."""
import os
import stat
import sys

ENTRY = (
    "My daughter rehearsed her apology to the goldfish all morning, bowed, "
    "and fed it double; by lunch it floated belly-up, and she whispered, "
    "\"See? Sorry fixes nothing,\" in my exact tired voice."
)


def main() -> int:
    # Gate validation: 1-240 characters, a single non-blank line.
    if not (1 <= len(ENTRY) <= 240):
        print(f"gate fail: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if "\n" in ENTRY or not ENTRY.strip():
        print("gate fail: not a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

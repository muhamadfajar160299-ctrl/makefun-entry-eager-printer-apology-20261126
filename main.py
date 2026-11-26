"""The Printer Apology — make.fun entry.

Writes one apology line from an office printer to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only,
deterministic, no network access.
"""

import os

ENTRY = "Sorry I jammed your report, but you fed me damp paper from 2019, stapled it twice, and still asked for colour."
# Gate: entry.txt must be UTF-8 text of 1 to 120 characters; this line is 110.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Grader reads entry.txt as another user: force world-readable mode
    # (plain open() under umask 0007 yields 0660, which the grader cannot read).
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

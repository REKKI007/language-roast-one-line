#!/usr/bin/env python3
"""One-Line Language Roast (make.fun u-kiencx-one-line-language-roast-2f3f1500).

Writes exactly one roast line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt). Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "JavaScript sorts [10, 9, 80] into [10, 80, 9] because it "
    "alphabetizes your numbers, like a librarian shelving math "
    "books by their first letter."
)

# Gate, checked at import time: 1-160 UTF-8 characters, one line,
# non-blank, ASCII only.
assert 1 <= len(LINE.encode("utf-8")) <= 160, "line must be 1-160 chars"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert LINE.count(".") == 1, "line must be a single sentence"
assert all(ord(ch) < 128 for ch in LINE), "line must be ASCII"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and verify what was actually written.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt content mismatch"
    assert 1 <= len(written.rstrip("\n").encode("utf-8")) <= 160
    print(f"Wrote {len(LINE)}-character roast to {path}")


if __name__ == "__main__":
    main()

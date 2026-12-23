#!/usr/bin/env python3
"""Entry for the make.fun bounty "Santa's Backup Reindeer: The One-Line
Naming Contest".

Writes one line, 160 characters or fewer, naming Santa's backup reindeer
to /output/entry.txt. The name does the joke: Debit is second-string by
definition, and his nose only lights up at the worst possible moment.
Offline, deterministic, stdlib only.
"""

import hashlib
import os
import sys

LINE = "Meet Debit, Rudolph's backup: his nose only glows when the card declines."
MAX_CHARS = 160


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert line.startswith("Meet Debit,"), "the line must name the reindeer"
    for needle in ("Rudolph's backup", "nose only glows", "card declines"):
        assert needle in line, f"missing naming detail: {needle}"
    assert line.index("declines") > len(line) // 2, "punchline lands late"


def main() -> int:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

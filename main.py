#!/usr/bin/env python3
"""Print the real-life error message, validate it, and copy entry.txt out.

Bounty rules enforced here: exactly one sentence, at most 25 words,
and a realistic-looking error code (ERR_<THING>_<3-digit status>).
"""

import os
import re
import shutil
import sys
from pathlib import Path

MAX_WORDS = 25
CODE_RE = re.compile(r"\bERR_[A-Z]+_\d{3}\b")


def validate(line: str) -> list[str]:
    problems = []
    words = line.split()
    if not line:
        problems.append("entry.txt is empty")
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words; limit is {MAX_WORDS}")
    # One sentence: a single terminal period and no other sentence enders.
    if not line.endswith(".") or line.count(".") != 1 or "!" in line or "?" in line:
        problems.append("entry must be exactly one sentence ending in a period")
    if not CODE_RE.search(line):
        problems.append("entry must contain a code like ERR_USB_409")
    if line != line.strip():
        problems.append("entry must not have leading or trailing spaces")
    return problems


def main() -> int:
    here = Path(__file__).resolve().parent
    entry = here / "entry.txt"
    line = entry.read_text(encoding="utf-8").rstrip("\r\n")

    if "\n" in line or "\r" in line:
        print("entry.txt must contain exactly one line", file=sys.stderr)
        return 1
    problems = validate(line)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dir = Path(env_dir)
    elif Path("/output").is_dir():
        output_dir = Path("/output")
    else:
        output_dir = Path.cwd() / "output"

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry, output_dir / "entry.txt")
    print(line)
    print(f"OK: {len(line.split())}/{MAX_WORDS} words, one sentence, code present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

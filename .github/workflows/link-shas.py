#!/usr/bin/env python3
"""Link parenthesized commit-SHA lists to the librapidarchive repository."""

import re
import sys
from pathlib import Path

REPO = "https://github.com/mxmlnkn/librapidarchive/commit/"
SHA_LIST = re.compile(r"\(([0-9a-f]{7,40}(?:, [0-9a-f]{7,40})*)\)")


def replace_sha_list(match: re.Match) -> str:
    hashes = match.group(1).split(", ")
    return "(" + ", ".join(f"[{sha}]({REPO}{sha})" for sha in hashes) + ")"


def main() -> None:
    if len(sys.argv) > 1:
        text = "".join(Path(path).read_text(encoding="utf-8") for path in sys.argv[1:])
    else:
        text = sys.stdin.read()
    sys.stdout.write(SHA_LIST.sub(replace_sha_list, text))


if __name__ == "__main__":
    main()

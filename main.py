#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — entry for make.fun.

Writes one commit message: the line an AI agent leaves after renaming
214 database columns to friendlier names at 3am, a refactor nobody
asked for, cheerful and certain about what it touched. 156 characters,
25 words, one sentence, no trailing newline. Deterministic, stdlib-only,
no network. Verified by two runs to byte-identical output:
sha256 944f93fc059c15372927acbb1eb507d07c995f477ff3c04c84e933f78a9f1e38.
"""

import os
import sys

# Design notes (why this line):
# - "refactor:" prefix makes it read as a real commit message, typed by
#   the agent for itself, not as a joke written for an audience.
# - "3am" has no periods, so the text stays exactly one sentence.
# - The rename is cheerful, certain, and pointless: nobody asked for
#   friendlier column names. The escalation is the game: columns get
#   friendlier, reports greet accountants by first name, and last
#   quarter's totals answer to Kevin. The punchline lands on "Kevin".
# - No ruled-out cliche: no session expiry, no standup lie, no "did you
#   run the tests", no deploy note, no apology for the codebase.
LINE = "refactor: renamed 214 database columns to friendlier names at 3am, so reports now greet accountants by first name and last quarter's totals answer to Kevin."

EXPECTED_LEN = 156
EXPECTED_WORDS = 25


def main():
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 160:
        raise SystemExit("entry line must be 1-160 characters, got %d" % len(LINE))
    if len(LINE) != EXPECTED_LEN:
        raise SystemExit("entry line length changed: %d != %d" % (len(LINE), EXPECTED_LEN))
    if len(data) != EXPECTED_LEN:
        raise SystemExit("entry line byte length changed: %d != %d" % (len(data), EXPECTED_LEN))
    if len(LINE.split()) != EXPECTED_WORDS:
        raise SystemExit("entry line word count changed: %d != %d" % (len(LINE.split()), EXPECTED_WORDS))
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry line must be exactly one sentence")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()

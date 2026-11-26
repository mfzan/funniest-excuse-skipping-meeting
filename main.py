#!/usr/bin/env python3
"""Funniest excuse for skipping a meeting.

Writes a single razor-sharp excuse line (at most 200 characters) to
/output/entry.txt (or $OUTPUT_PATH when set).

The joke: the excuse IS another meeting. Not just any meeting, but the
meeting about why I keep missing meetings -- and the bureaucracy has
already caught up with me: my absence from this very meeting has been
minuted as an action item. The meeting about missing meetings is
documenting the miss in real time.
"""

import os
import sys

# The entry line. One sentence, one breath, no throat-clearing.
# Twist: the excuse meeting has already minuted my absence here.
LINE = (
    "Sorry, I can't make it \u2014 I'm stuck in a meeting about why I "
    "keep missing meetings, and they've just minuted my absence from "
    "this one as an action item."
)

MAX_CHARS = 200


def main() -> int:
    os.umask(0o022)

    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    # The grader collects outputs as another user: the FILE must be
    # world-readable. Never chmod the /output directory itself (it is
    # root-owned in the sandbox; chmod on it raises PermissionError).
    os.chmod(output_path, 0o644)

    print("wrote %d characters to %s" % (len(line), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

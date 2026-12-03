#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - make.fun entry writer.

Writes a single one-line excuse, in the alarm clock's own first-person
voice, to entry.txt inside the output directory.
"""

import os
import stat

ENTRY = "I watched you scroll till 4am, so I called in sick at 7am for both of us."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        try:
            os.makedirs(out_dir, mode=0o755)
        except OSError:
            # Directory may have been created concurrently; if it still
            # does not exist, the write below will raise.
            if not os.path.isdir(out_dir):
                raise
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

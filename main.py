"""Copy the bundled GPS one-liner to the grader output dir.

Reads text.txt next to this script and writes it verbatim to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR /entry.txt when set).
"""

import os
import shutil
import sys


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(script_dir, "text.txt")

    # The sealed scorer requires 1-200 chars of UTF-8 text; refuse to
    # emit an empty file rather than silently producing an invalid entry.
    if not os.path.isfile(src) or os.path.getsize(src) == 0:
        sys.stderr.write("text.txt missing or empty\n")
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = script_dir

    dst = os.path.join(out_dir, "entry.txt")

    if os.path.abspath(src) == os.path.abspath(dst):
        return 0

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())

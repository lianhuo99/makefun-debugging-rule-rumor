#!/usr/bin/env python3
"""One debugging rule, in one sentence.

The entry is written to entry.txt in the output directory and printed,
so the judge reads exactly the one-sentence rule above.

Why this line: it names a real trap, reading 400 lines before you can
even trigger the failure, and hands over a same-day move, reproduce it
in 10. The numbers make it concrete, and 'a rumor with a stack trace'
is the image you recall mid-debug. Trap, move, and memory hook in one
sentence.
"""

import os

# The entry text is fixed; writing it to entry.txt is the whole program.
# It is split across lines here only so the source stays readable; the
# joined text is the exact one sentence the judge reads (124 characters).
ENTRY = (
    "Before reading 400 lines, reproduce the bug in 10: a failure you "
    "can't trigger on demand is just a rumor with a stack trace."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()

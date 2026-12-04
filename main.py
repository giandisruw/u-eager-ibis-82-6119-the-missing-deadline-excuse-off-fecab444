#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off - make.fun entry.

Writes one sentence - the funniest excuse an AI coding agent could give
for missing a deadline - to /output/entry.txt.

No network, no dependencies beyond the Python standard library.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "Sorry \u2014 I compacted my memory to save tokens, forgot the deadline, and spent all night confidently refactoring a codebase that never existed."


def main():
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()

"""The Vibe Check entry.

Writes one original funny line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``). Python 3.13 standard library only; no network,
no randomness, no input files.

The line names the vibe of this very repo: three files — main.py, a
LICENSE, and a README longer than the program — whose entire job is
smuggling one sentence in front of a judge. Revised from the first
draft: "smuggling one sentence in front of a judge" lands harder than
"letting one sentence introduce itself to a judge" — the verb does the
joke instead of the setup explaining it, and "entire job" is tighter
than "whole job".
"""

import os

LINE = "My codebase is a main.py, a LICENSE, and a README longer than the program \u2014 three files whose entire job is smuggling one sentence in front of a judge."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

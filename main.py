#!/usr/bin/env python3
"""u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68 -- make.fun entry for "One Line: Your Wi-Fi Router Finally Confesses".

The entry text is a deadpan clock-out confession: the router does not die, it quits at the ninth 'one more episode', the specific grudge of a router that survived your movie nights.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 94 characters, inside the gate of 1 to 280.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "I don't die every night; I clock out the moment you say 'one more episode' for the ninth time."


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()

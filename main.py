#!/usr/bin/env python3
"""Entry generator for the make.fun "Late Line, Big Laugh" competition.

Writes a single one-line excuse for being late to work into the output file
(default /output/entry.txt, or $MAKEFUN_OUTPUT_DIR) and prints it to stdout.
Deterministic, stdlib only, no network.
"""
import os


def main() -> None:
    line = (
        "A bald eagle nested on my windshield \u2014 the Bald and Golden Eagle "
        "Protection Act makes moving it a $15,000 federal crime"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()

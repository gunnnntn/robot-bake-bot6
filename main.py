#!/usr/bin/env python3
"""Publish the pre-rendered entry.png to the make.fun output directory.

Stdlib only. Source lookup order: $MAKEFUN_BOT_DIR, this file's directory,
then the current working directory. Destination: $MAKEFUN_OUTPUT_DIR,
defaulting to /output.
"""
import os
import shutil
import sys


def find_source():
    candidates = []
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        candidates.append(bot_dir)
    candidates.append(os.path.dirname(os.path.abspath(__file__)))
    candidates.append(os.getcwd())
    for base in candidates:
        path = os.path.join(base, "entry.png")
        if os.path.isfile(path):
            return path
    return None


def main():
    source = find_source()
    if source is None:
        print("entry.png not found", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(source) != os.path.abspath(dest):
        shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())

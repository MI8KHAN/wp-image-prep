#!/usr/bin/env python3
"""SEO-rename images before WordPress upload and report oversized files."""
import argparse
import os
import re


DEFAULT_MAX_KB = 500


def slug(name):
    stem=os.path.splitext(name)[0].lower(); return re.sub(r'[^a-z0-9]+','-',stem).strip('-')


def main(folder, max_kb=DEFAULT_MAX_KB):
    for f in sorted(os.listdir(folder)):
        if f.lower().endswith(('.jpg','.jpeg','.png','.webp')):
            size = os.path.getsize(os.path.join(folder, f))
            warning = " OVERSIZED" if size > max_kb * 1024 else ""
            print(f"{f} -> {slug(f)}{os.path.splitext(f)[1].lower()} ({size // 1024} KB){warning}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", default=".")
    parser.add_argument("--max-kb", type=int, default=DEFAULT_MAX_KB,
                        help="flag images larger than this many KB (default: %(default)s)")
    args = parser.parse_args()
    if args.max_kb < 0:
        parser.error("--max-kb must be non-negative")
    main(args.folder, args.max_kb)

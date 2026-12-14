"""CLI for data-csv-normaliser."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import normalise_csv_text, normalise_file


def build_parser():
    p = argparse.ArgumentParser(
        prog="data-csv-normaliser", description="Normalise messy CSVs to RFC-4180."
    )
    p.add_argument("input", nargs="?", default="-", type=Path)
    p.add_argument("--output", "-o", type=Path)
    p.add_argument("--delimiter", default=None, help="force a delimiter, e.g. ; or a tab")
    p.add_argument("--stats", action="store_true", help="print stats JSON to stderr")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if str(args.input) == "-":
            text = sys.stdin.read()
            output, stats = normalise_csv_text(
                text, delimiter=("\t" if args.delimiter == "\\t" else args.delimiter)
            )
        else:
            if args.delimiter:
                text = args.input.read_text(encoding="utf-8-sig")
                output, stats = normalise_csv_text(
                    text, delimiter=("\t" if args.delimiter == "\\t" else args.delimiter)
                )
                stats["encoding"] = "utf-8-sig"
            else:
                output, stats = normalise_file(args.input)
        if args.output:
            args.output.write_text(output, encoding="utf-8", newline="")
        else:
            sys.stdout.write(output)
        if args.stats:
            print(json.dumps(stats), file=sys.stderr)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

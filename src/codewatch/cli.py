"""Command-line entry point. Currently a stub; see the CLI issues in Sprint 1."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from codewatch import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="codewatch",
        description="Estimate how likely Python code is to be AI-generated. "
        "Output is a risk band with reasons: a signal, not a verdict.",
    )
    parser.add_argument("--version", action="version", version=f"codewatch {__version__}")
    sub = parser.add_subparsers(dest="command")

    analyze = sub.add_parser("analyze", help="Analyze a GitHub repo URL, a file, or pasted code")
    analyze.add_argument("source", help="GitHub URL or path to a Python file")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "analyze":
        print("Not implemented yet. See the open issues to help build this.")
        return 0
    build_parser().print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

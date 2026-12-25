"""Command-line interface for ``lmb``.

Registers the subcommand interface ``lmb doctor|list|package|verify|remove``.
This module is a scaffold: command behaviour, options, and UX are implemented
by the corresponding feature issues.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

SUBCOMMANDS = ("doctor", "list", "package", "verify", "remove")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lmb",
        description=(
            "Package custom or forked llama.cpp builds as LM Studio Engine "
            "Protocol runtimes."
        ),
    )
    subparsers = parser.add_subparsers(
        dest="command",
        metavar="{" + ",".join(SUBCOMMANDS) + "}",
    )
    for command in SUBCOMMANDS:
        subparsers.add_parser(command, help=f"Placeholder for the '{command}' command.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the ``lmb`` command-line interface."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    print(f"lmb: '{args.command}' is not implemented yet", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

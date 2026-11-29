"""Command-line entry point."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from pokesearch import __version__
from pokesearch.search import search


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pokesearch", description="Search for Pokémon.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("query", help="Name (or part of a name) to search for")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    results = search(args.query)
    if not results:
        print(f"No results for {args.query!r}")
        return 1
    for name in results:
        print(name)
    return 0

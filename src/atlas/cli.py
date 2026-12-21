"""Command-line interface for the feasibility atlas."""

import argparse
from pathlib import Path

import requests

from .io import read_fasta
from .sequence import stats


def _stats_command(args: argparse.Namespace) -> None:
    """Print sequence statistics for a FASTA file."""
    for record in read_fasta(args.fasta):
        record_stats = stats(record)
        print(
            f"{record_stats.accession}\t{record_stats.length}\t"
            f"{record_stats.gc_fraction:.6f}\t{record_stats.alanine_fraction:.6f}\t"
            f"{record_stats.glycine_fraction:.6f}\t{record_stats.repeat_score:.6f}"
        )


def _download_command(args: argparse.Namespace) -> None:
    """Download a URL to a local path."""
    response = requests.get(args.url, timeout=60)
    response.raise_for_status()
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(response.content)
    print(output)


def build_parser() -> argparse.ArgumentParser:
    """Build the atlas argument parser."""
    parser = argparse.ArgumentParser(prog="atlas")
    subcommands = parser.add_subparsers(dest="command", required=True)

    stats_parser = subcommands.add_parser("stats")
    stats_parser.add_argument("fasta")
    stats_parser.set_defaults(handler=_stats_command)

    download_parser = subcommands.add_parser("download")
    download_parser.add_argument("url")
    download_parser.add_argument("out")
    download_parser.set_defaults(handler=_download_command)
    return parser


def main() -> None:
    """Run the command-line interface."""
    args = build_parser().parse_args()
    args.handler(args)


if __name__ == "__main__":
    main()

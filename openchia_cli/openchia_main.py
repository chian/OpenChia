"""The installed ``openchia`` command: open the interface, on a folder or a run when one is named."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

DESCRIPTION = """OpenChia builds Episodes on GPAL. Its interface is a conversation in which
everything you and the model do acts on Episodes.

With nothing open, plain words are the task of a new GPAL run. With a folder
open (/open, or --folder), they go to the designing Episode working on it.
While an Episode is at work, they are a message from its parent, shown to it
at its next go. A turn closes only when that Episode's own stop rule ends it,
and closing the interface never stops a run. /help lists the commands."""


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="openchia", description=DESCRIPTION, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--folder", help="open this Episode folder")
    parser.add_argument("--watch", metavar="DIR", help="follow the run recorded in DIR")
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    arguments = _parser().parse_args(sys.argv[1:] if argv is None else argv)
    # Imported only now: --help needs none of the shell.
    from cli import main as shell_main

    shell_main(folder=arguments.folder, run_dir=arguments.watch)


if __name__ == "__main__":
    main()

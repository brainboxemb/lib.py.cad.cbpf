"""Generate stable and development Markdown from published evidence."""

import argparse
from pathlib import Path

from forge_dev_tools.pages.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource


def main() -> None:
    """Generate Markdown, without building or running CAD."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--history-out", type=Path)
    parser.add_argument("--data-out", type=Path)
    parser.add_argument("--repository", default="brainboxemb/lib.py.cad.forge.DEV")
    args = parser.parse_args()
    SiteGenerator(GitSource(args.root), args.repository).generate(
        args.out, args.history_out, data_root=args.data_out
    )


if __name__ == "__main__":
    main()

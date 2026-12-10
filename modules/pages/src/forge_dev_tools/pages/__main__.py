"""Generate stable and development Markdown from published evidence."""

import argparse
from pathlib import Path

from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource


def main() -> None:
    """Generate Markdown, without building or running CAD."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--lane", choices=("all", "main", "dev", "test"), default="all")
    parser.add_argument("--history-out", type=Path)
    parser.add_argument(
        "--current-only", action="store_true", help="Omit history in draft previews."
    )
    parser.add_argument("--data-out", type=Path)
    parser.add_argument("--repository", default="brainboxemb/lib.py.cad.cbpf")
    args = parser.parse_args()
    generator = SiteGenerator(GitSource(args.root), args.repository)
    if args.lane == "all":
        generator.generate(
            args.out,
            args.history_out,
            data_root=args.data_out,
            include_history=not args.current_only,
        )
    else:
        history = args.history_out or args.out.parent / "history-content"
        generator.generate_lane(
            args.lane,
            args.out,
            history,
            data_root=args.data_out,
            include_history=not args.current_only,
        )


if __name__ == "__main__":
    main()

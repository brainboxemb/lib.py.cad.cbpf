"""Stage legacy family pages for a same-evidence rendered comparison."""

import argparse
import json
from pathlib import Path

from forge_dev_tools.pages.content.api_pages import write_modeling_pages


def main() -> None:
    """Stage only current modeling pages, without fetching or executing CAD."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.data.read_text(encoding="utf-8"))
    if not payload.get("specifications"):
        raise ValueError("Reference requires normalized specification evidence")
    write_modeling_pages(args.out, payload, native_specifications=False)


if __name__ == "__main__":
    main()

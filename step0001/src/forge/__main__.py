"""Run a Python model file without a backend."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from forge.engine import ForgeEngine


def main() -> None:
    """Execute the user model and print inspectable IR."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    args = parser.parse_args()
    ir = ForgeEngine().load_model(args.model)
    print(json.dumps({"type": "box", **asdict(ir)}, indent=2))


if __name__ == "__main__":
    main()

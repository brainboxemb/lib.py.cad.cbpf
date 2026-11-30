"""Run a Python model file without a backend."""

import argparse
import json
import sys
from contextlib import redirect_stdout
from pathlib import Path

from forge.diagnostics import ForgeError
from forge.engine import ForgeEngine


def main() -> None:
    """Execute the user model and emit IR or a structured diagnostic."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--error-format", choices=("text", "json"), default="text")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()
    try:
        # Keep user script output away from the machine-readable IR stream.
        with redirect_stdout(sys.stderr):
            ir = ForgeEngine().load_model(args.model)
    except ForgeError as error:
        if args.debug:
            raise
        diagnostic = (
            json.dumps(error.to_dict(), indent=2)
            if args.error_format == "json"
            else error.render()
        )
        print(diagnostic, file=sys.stderr)
        raise SystemExit(1) from None
    print(json.dumps(ir.to_dict(), indent=2))


if __name__ == "__main__":
    main()

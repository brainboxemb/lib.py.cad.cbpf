"""Load or execute a Python model file."""

import argparse
import json
import sys
from contextlib import redirect_stdout
from dataclasses import asdict
from pathlib import Path

from forge.diagnostics import ForgeError
from forge.forge import Forge


def main() -> None:
    """Execute the user model and emit IR or a structured diagnostic."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--error-format", choices=("text", "json"), default="text")
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--backend", choices=("solidcraft", "stub"))
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--save", type=Path)
    parser.add_argument("--screenshot", type=Path)
    args = parser.parse_args()
    if not args.backend and (args.workspace or args.save or args.screenshot):
        parser.error("Backend options require --backend")
    if args.backend == "stub" and args.workspace:
        parser.error("--workspace is only supported by SolidCraft")
    try:
        # Keep user script output away from the machine-readable IR stream.
        with redirect_stdout(sys.stderr):
            forge = Forge()
            ir = forge.load_model(args.model)
            if args.backend == "solidcraft":
                from forge.backend.solidcraft import SolidCraftBackend

                forge.configure_backend(SolidCraftBackend(workspace=args.workspace))
            elif args.backend == "stub":
                from forge.backend.stub import StubBackend

                forge.configure_backend(StubBackend())
            if args.backend:
                with forge as active:
                    result = active.execute(ir)
                    if args.save:
                        active.save(args.save)
                    if args.screenshot:
                        active.screenshot(args.screenshot)
                data = asdict(result)
            else:
                data = ir.to_dict()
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
    print(json.dumps(data, indent=2, default=str))


if __name__ == "__main__":
    main()

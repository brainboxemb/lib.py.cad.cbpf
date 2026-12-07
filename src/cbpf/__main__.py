"""Load or execute a Python model file."""

import argparse
import json
import logging
import os
import sys
from contextlib import redirect_stdout
from dataclasses import asdict
from pathlib import Path

from cbpf.forge import Forge
from cbpf.shared.diagnostics import ForgeError


def main() -> None:
    """Execute the user model and emit IR or a structured diagnostic."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--error-format", choices=("text", "json"), default="text")
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--log-dir", type=Path)
    parser.add_argument("--import-path", action="append", default=[], metavar="GLOB")
    parser.add_argument(
        "--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"), default="INFO"
    )
    parser.add_argument("--backend", choices=("solidcraft",))
    parser.add_argument("--connector-fixture", type=Path)
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--save", type=Path)
    parser.add_argument("--screenshot", type=Path)
    args = parser.parse_args()
    if not args.backend and (
        args.workspace or args.save or args.screenshot or args.connector_fixture
    ):
        parser.error("Backend options require --backend")
    if args.connector_fixture and (args.save or args.screenshot):
        parser.error("Scripted connector cannot produce native artifacts")
    # Capture trusted native host configuration before running model code.
    workspace = args.workspace
    allowed_paths: tuple[str, ...] = ()
    if args.backend == "solidcraft" and args.connector_fixture is None:
        workspace = (workspace or Path.cwd()).resolve()
        allowed_paths = tuple(
            path
            for path in os.environ.get("CBPF_SOLIDCRAFT_ALLOWED_PATHS", "").split(
                os.pathsep
            )
            if path
        )
    logging.getLogger("cbpf").addHandler(logging.NullHandler())
    if args.error_format == "text":
        logger = logging.getLogger("cbpf")
        logger.setLevel(args.log_level)
        handler = logging.StreamHandler(sys.stderr)
        handler.setLevel(args.log_level)
        logger.addHandler(handler)
    forge = Forge()
    try:
        # Keep user script output away from the machine-readable IR stream.
        with redirect_stdout(sys.stderr):
            if args.log_dir is not None:
                forge.configure_logging(args.log_dir, level=args.log_level)
            if args.import_path:
                forge.set_import_paths(args.import_path)
            ir = forge.load_file_model(args.model)
            if args.backend == "solidcraft":
                from cbpf.backend.solidcraft import (
                    Connector,
                    SolidCraftBackend,
                    SolidCraftConnector,
                )

                connector: Connector
                if args.connector_fixture:
                    from cbpf.backend.solidcraft import StubConnector

                    try:
                        exchanges = json.loads(
                            args.connector_fixture.read_text(encoding="utf-8")
                        )
                    except (OSError, ValueError) as error:
                        raise ForgeError(
                            "CONNECTOR_FIXTURE_INVALID",
                            str(error),
                            "backend_configuration",
                        ) from error
                    connector = StubConnector(exchanges)
                else:
                    assert workspace is not None
                    connector = SolidCraftConnector(
                        ("solidcraft-cli",), workspace, allowed_paths=allowed_paths
                    )
                forge.configure_backend(
                    SolidCraftBackend(workspace=workspace, connector=connector)
                )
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
                forge.close()
    except ForgeError as error:
        try:
            forge.close()
        except Exception as cleanup:
            error.add_note(str(cleanup))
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

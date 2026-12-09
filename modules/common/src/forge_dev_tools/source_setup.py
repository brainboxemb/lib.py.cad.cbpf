"""Install external dependencies for explicit repository source roots."""

import argparse
import os
import re
import subprocess
import sys
import tomllib
from collections.abc import Sequence
from pathlib import Path

QUALIFICATION_OWNERS = ("common", "verification", "documentation", "build")
SOURCE_TOOLING_ID = ":".join(QUALIFICATION_OWNERS)


def main() -> None:
    """Prepare source tooling without building its local distributions."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", type=Path)
    parser.add_argument("--github-env", type=Path)
    parser.add_argument(
        "--test", action="store_true", help="Include declared test extras"
    )
    parser.add_argument("packages", nargs="+", type=Path)
    args = parser.parse_args()
    requirements = external_requirements(args.packages, include_tests=args.test)
    if args.product is not None:
        requirements.append(str(args.product.resolve()))
    if requirements:
        subprocess.run(
            [sys.executable, "-I", "-m", "pip", "install", *requirements],
            check=True,
        )
    if args.github_env is not None:
        with args.github_env.open("a", encoding="utf-8") as stream:
            stream.write(f"PYTHONPATH={source_path(args.packages)}\n")


def qualification_packages(root: Path) -> tuple[Path, ...]:
    """Return the four explicitly owned qualification modules."""
    return tuple(root / "modules" / name for name in QUALIFICATION_OWNERS)


def source_path(packages: Sequence[Path]) -> str:
    """Return the ordered absolute Python import roots."""
    return os.pathsep.join(str((package / "src").resolve()) for package in packages)


def external_requirements(
    packages: Sequence[Path], *, include_tests: bool = False
) -> list[str]:
    """Read declared pins and validate the explicit local dependency closure."""
    projects = [
        tomllib.loads((package / "pyproject.toml").read_text(encoding="utf-8"))[
            "project"
        ]
        for package in packages
    ]
    local = {project["name"]: project["version"] for project in projects}
    if len(local) != len(projects):
        raise ValueError("Duplicate tooling distribution")
    external: set[str] = set()
    for project in projects:
        requirements = list(project.get("dependencies", []))
        if include_tests:
            requirements.extend(
                project.get("optional-dependencies", {}).get("test", [])
            )
        for requirement in requirements:
            match = re.match(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", requirement)
            if match is None:
                raise ValueError(f"Invalid requirement: {requirement}")
            name = re.sub(r"[-_.]+", "-", match.group().lower())
            if name in local:
                if requirement != f"{name}=={local[name]}":
                    raise ValueError(f"Incompatible local requirement: {requirement}")
            elif name.startswith("forge-dev-"):
                raise ValueError(f"Missing local dependency: {name}")
            else:
                external.add(requirement)
    return sorted(external)


if __name__ == "__main__":
    main()

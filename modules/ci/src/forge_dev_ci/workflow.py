"""GitHub workflow operations owned by CI; no CAD dependency."""

import argparse
import json
import os
import re
import subprocess
import tempfile
import tomllib
import venv
from pathlib import Path


def main() -> None:
    """Run one explicitly selected workflow operation."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("pages", "history"):
        command = commands.add_parser(name)
        command.add_argument("lane", choices=("main", "dev"))
    commands.add_parser("extended")
    commands.add_parser("module-test")
    args = parser.parse_args()
    if args.command == "pages":
        request_workflow("pages.yml", "main", lane=args.lane)
    elif args.command == "history":
        step = os.environ["STEP"]
        if not re.fullmatch(r"step[0-9]{4}", step):
            raise ValueError("Invalid history step")
        request_workflow("history.yml", "main", mode="append", lane=args.lane, step=step)
    elif args.command == "extended":
        request_extended(Path.cwd())
    else:
        run_module_tests(Path.cwd())


def request_workflow(
    workflow: str, ref: str, *, repository: str | None = None,
    strict: bool = False, **inputs: str
) -> None:
    """Request downstream work without invalidating successful primary evidence."""
    command = [
        "gh",
        "workflow",
        "run",
        workflow,
        "--ref",
        ref,
        "--repo",
        repository or os.environ["GITHUB_REPOSITORY"],
    ]
    for name, value in inputs.items():
        command.extend(("-f", f"{name}={value}"))
    try:
        subprocess.run(command, check=True)
    except (OSError, subprocess.CalledProcessError) as error:
        if strict:
            raise
        print(
            f"::warning::{workflow} dispatch failed for {ref}, "
            f"{inputs!r}; retry the independent workflow: {error}",
            flush=True,
        )


def request_extended(root: Path) -> None:
    """Request Extended only for the published primary qualification manifests."""
    for manifest in sorted((root / "build").glob("step*/manifest.json")):
        try:
            row = json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if row.get("native_scope") != "primary":
            continue
        request_workflow(
            "extended-models.yml",
            os.environ["GITHUB_REF_NAME"],
            source_sha=os.environ["GITHUB_SHA"],
            step=row["step"],
            evidence_sha=os.environ["EVIDENCE_SHA"],
        )


def run_module_tests(root: Path) -> None:
    """Run one owner and retain its exact result when using a resolved plan."""
    digest = os.environ.get("MODULE_PLAN_DIGEST")
    if not digest:
        _run_module_tests(root)
        return
    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    if (
        source != os.environ.get("MODULE_SOURCE")
        or not re.fullmatch(r"sha256:[a-f0-9]{64}", digest)
    ):
        raise ValueError("Package checkout or plan identity differs")
    record = {
        "schema": 1, "parent_run": os.environ.get("PARENT_RUN", ""),
        "plan_digest": digest, "source_sha": source,
        "module_run_id": int(os.environ["GITHUB_RUN_ID"]),
        "module_run_attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]),
        "owner": os.environ["MODULE"], "mode": os.environ["MODULE_MODE"],
        "checks": owner_checks(),
        "result": "failed",
    }
    try:
        _run_module_tests(root)
        record["result"] = "passed"
    finally:
        output = root / "build/module-tests"
        output.mkdir(parents=True, exist_ok=True)
        (output / "result.json").write_text(json.dumps(record), encoding="utf-8")


def owner_checks() -> list[str]:
    """Return only the work selected for the owner by the resolved matrix."""
    if not os.environ.get("MODULE_PLAN_DIGEST"):
        return ["tests"]
    flags = {
        name: os.environ.get(f"MODULE_{name.upper()}")
        for name in ("static", "suite")
    }
    if any(value not in {"true", "false"} for value in flags.values()):
        raise ValueError("Invalid selected package checks")
    checks = [
        label for name, label in (("static", "static"), ("suite", "tests"))
        if flags[name] == "true"
    ]
    if not checks:
        raise ValueError("No selected package checks")
    return checks


def run_owner_static(
    root: Path, python: str, env: dict, module: str,
    output: Path,
) -> None:
    """Run the existing static audit tools against only the selected owner."""
    metadata = tomllib.loads((root / "modules/build/pyproject.toml").read_text(
        encoding="utf-8"
    ))
    requirements = metadata["project"]["dependencies"]
    pins = []
    for tool in ("ruff", "mypy", "types-PyYAML"):
        found = [requirement for requirement in requirements
                 if requirement.startswith(tool + "==")]
        if len(found) != 1:
            raise ValueError(f"Missing exact static tool pin: {tool}")
        pins.extend(found)
    subprocess.run([python, "-m", "pip", "install", *pins], cwd=root,
                   env=env, check=True)
    # Build's model probe and Archive's maintenance command resolve optional
    # product/tool imports. Expose source roots to mypy only, not to the suite.
    # Imported source is available for types; only this owner's diagnostics count.
    roots = [root / "src", *sorted((root / "modules").glob("*/src"))]
    static_env = {
        **env, "MYPYPATH": os.pathsep.join(str(path.resolve()) for path in roots),
    }
    source = f"modules/{module}/src"
    tests = f"modules/{module}/tests"
    commands = [
        ("ruff check", [python, "-m", "ruff", "check", source, tests]),
        ("ruff format", [python, "-m", "ruff", "format", "--diff", source, tests]),
        ("mypy", [python, "-m", "mypy", "--explicit-package-bases", "--follow-imports=silent", source]),
    ]
    with (output / "static.log").open("w", encoding="utf-8") as log:
        for name, command in commands:
            result = subprocess.run(
                command, cwd=root, env=static_env, text=True,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
            )
            print(f"{name}: {result.stdout}", flush=True)
            log.write(f"{name}\n{result.stdout}\n")
            result.check_returncode()
        log.write("Static checks passed\n")


def _run_module_tests(root: Path) -> None:
    """Prepare the matrix closure and run its owned tests without CAD."""
    module = os.environ["MODULE"]
    runner = os.environ["RUNNER"]
    mode = os.environ.get("MODULE_MODE", "installed")
    if mode not in {"source", "installed"}:
        raise ValueError(f"Unknown module test mode: {mode}")
    if not re.fullmatch(r"[a-z][a-z0-9-]*", module):
        raise ValueError("Invalid module name")
    if runner not in {"pytest", "unittest"}:
        raise ValueError("Unknown module test runner")
    prefix = Path(os.environ["RUNNER_TEMP"]) / "module-venv"
    venv.EnvBuilder(with_pip=True).create(prefix)
    python = str(prefix / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
    packages = os.environ["PACKAGES"].split()
    if not packages:
        raise ValueError("Missing module installation closure")
    checks = owner_checks()
    env = {**os.environ, "VIRTUAL_ENV": str(prefix)}
    audit = env.pop("CR0457_STATIC_VALIDATION", "") == "1"
    # The outer workflow receipt must not change tests of the runner itself.
    for key in ("MODULE_PLAN_DIGEST", "MODULE_SOURCE", "PARENT_RUN",
                "MODULE_SUITE", "MODULE_STATIC", "MODULE_PLAN_MODE", "PARENT_PLAN_DIGEST"):
        env.pop(key, None)
    env["PATH"] = str(Path(python).parent) + os.pathsep + env["PATH"]
    print(f"tool_test: {module} ({mode})", flush=True)
    env.pop("PYTHONPATH", None)
    if mode == "installed":
        subprocess.run(
            [python, "-m", "pip", "install", *packages],
            cwd=root,
            env=env,
            check=True,
        )
    else:
        paths = []
        for package in packages:
            if not re.fullmatch(r"\./modules/[a-z][a-z0-9-]*(\[test\])?", package):
                raise ValueError(f"Invalid source module path: {package}")
            paths.append(package.removesuffix("[test]"))
        if len(set(paths)) != len(paths) or paths[-1] != f"./modules/{module}":
            raise ValueError("Invalid source module closure")
        with tempfile.TemporaryDirectory(prefix="module-source-") as directory:
            output = Path(directory) / "source.env"
            subprocess.run(
                [
                    python, "-I", "modules/common/src/forge_dev_tools/source_setup.py",
                    "--test", "--github-env", str(output), *paths,
                ],
                cwd=root,
                env=env,
                check=True,
            )
            expected = os.pathsep.join(
                str((root / path / "src").resolve()) for path in paths
            )
            if output.read_text(encoding="utf-8").splitlines() != [
                f"PYTHONPATH={expected}"
            ]:
                raise ValueError("Unexpected module source roots")
            env["PYTHONPATH"] = expected
    subprocess.run([python, "-m", "pip", "check"], cwd=root, env=env, check=True)
    if module == "pages":
        subprocess.run(
            [
                python,
                "-c",
                "from importlib.util import find_spec; "
                'assert find_spec("forge_dev_tools.runner") is None',
            ],
            cwd=root,
            env=env,
            check=True,
        )

    output = root / "build/module-tests"
    output.mkdir(parents=True, exist_ok=True)
    tests = f"modules/{module}/tests"
    if audit and module in {
        "common", "verification", "documentation", "build", "archive", "pages",
    }:
        checks = ["static", *checks]
    if "static" in checks:
        run_owner_static(root, python, env, module, output)
    if "tests" not in checks:
        return
    if runner == "pytest":
        subprocess.run(
            [
                python,
                "-m",
                "pytest",
                tests,
                "-q",
                f"--junitxml={output / (module + '.xml')}",
            ],
            cwd=root,
            env=env,
            check=True,
        )
        return

    command = [
        python, "-m", "unittest", "discover", "-s", tests, "-p", "test_*.py", "-v"
    ]
    with (output / f"{module}.log").open("w", encoding="utf-8") as log:
        with subprocess.Popen(
            command,
            cwd=root,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        ) as process:
            assert process.stdout is not None
            for line in process.stdout:
                print(line, end="", flush=True)
                log.write(line)
            if process.wait():
                raise subprocess.CalledProcessError(process.returncode, command)


if __name__ == "__main__":
    main()

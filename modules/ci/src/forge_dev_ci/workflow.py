"""GitHub workflow operations owned by CI; no CAD dependency."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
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


def request_workflow(workflow: str, ref: str, **inputs: str) -> None:
    """Request downstream work without invalidating successful primary evidence."""
    command = [
        "gh",
        "workflow",
        "run",
        workflow,
        "--ref",
        ref,
        "--repo",
        os.environ["GITHUB_REPOSITORY"],
    ]
    for name, value in inputs.items():
        command.extend(("-f", f"{name}={value}"))
    try:
        subprocess.run(command, check=True)
    except (OSError, subprocess.CalledProcessError) as error:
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
        "result": "failed",
    }
    try:
        _run_module_tests(root)
        record["result"] = "passed"
    finally:
        output = root / "build/module-tests"
        output.mkdir(parents=True, exist_ok=True)
        (output / "result.json").write_text(json.dumps(record), encoding="utf-8")


def audit_inventory(root: Path, python: str, env: dict, module: str, mode: str) -> None:
    """One-off same-checkout collection comparison for CR 0457."""
    owners = ("common", "verification", "documentation", "build")
    if mode != "installed":
        raise ValueError("Inventory comparison requires the installed package mode")
    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    ignore = "--ignore=modules/documentation/tests/test_api_contracts.py"

    def collect(paths, environment):
        command = [python, "-m", "pytest", "--collect-only", "-q",
                   "-p", "no:cacheprovider", ignore, *paths]
        result = subprocess.run(
            command, cwd=root, env=environment, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        if result.returncode:
            print(result.stdout, flush=True)
            result.check_returncode()
        return [line for line in result.stdout.splitlines()
                if line.startswith("modules/") and "::" in line]

    def report(kind, owner, nodes):
        selected = sorted(node for node in nodes if node.startswith(f"modules/{owner}/tests/"))
        if not selected or len(selected) != len(set(selected)):
            raise ValueError(f"Invalid collected inventory for {owner}")
        digest = hashlib.sha256("\n".join(selected).encode()).hexdigest()
        print(f"MODULE INVENTORY {kind} {owner} {len(selected)} {digest} source={source}", flush=True)

    report("installed", module, collect([f"modules/{module}/tests"], env))
    if module == "build":
        aggregate_env = dict(env)
        aggregate_env["PYTHONPATH"] = os.pathsep.join(
            str(root / "modules" / owner / "src") for owner in owners
        )
        aggregate_env["FORGE_CONTRACT_SCOPE"] = "active"
        nodes = collect([f"modules/{owner}/tests" for owner in owners], aggregate_env)
        for owner in owners:
            report("aggregate", owner, nodes)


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
    env = {**os.environ, "VIRTUAL_ENV": str(prefix)}
    env["PATH"] = str(Path(python).parent) + os.pathsep + env["PATH"]
    print(f"tool_test: {module} ({mode})", flush=True)
    env.pop("PYTHONPATH", None)
    inventory_audit = env.pop("MODULE_INVENTORY_AUDIT", "") == "1"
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
    if inventory_audit and module in {"common", "verification", "documentation", "build"}:
        audit_inventory(root, python, env, module, mode)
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

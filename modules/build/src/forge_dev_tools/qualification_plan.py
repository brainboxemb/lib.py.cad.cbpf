"""Construct the qualification check graph without executing it."""

import os
import sys
from pathlib import Path
from typing import Any

from forge_dev_tools.checks import Check
from forge_dev_tools.layout import package_name, step_name, test_config_path
from forge_dev_tools.selection import validate_layer_order
from forge_dev_tools.source_setup import qualification_packages, source_path
from forge_dev_tools.test_layout import layered, native_roots


def build_checks(
    root: Path,
    step: Path,
    output: Path,
    layers: list[str],
    dev: Path,
    clean: Path,
    strategy: str,
    runtime_cache: Path,
    *,
    complete_docs: bool = True,
    fast_source: bool = False,
    aggregate_tooling: bool = True,
    separate_modules: bool = False,
) -> list[Check]:
    """Construct the ordered checks for the selected layers and source layout."""
    host = sys.executable
    ordered = step == root and (root / "modules/build").is_dir()
    if ordered:
        validate_layer_order(layers)
    if separate_modules:
        if not ordered:
            raise ValueError("Separate module checks require the active source root")
        aggregate_tooling = False
    if fast_source and set(layers) & {"integration", "backend"}:
        raise ValueError("Source feedback cannot run integration or native tests")
    python = host if fast_source else python_executable(dev)
    source_tooling = ordered and os.environ.get("PYTHONPATH") == source_path(
        qualification_packages(root)
    )
    dev_needs = () if fast_source else ("dev_install",)
    tests = output / "tests"
    checks: list[Check] = []
    stop = ("-x",) if strategy == "fail-fast" else ()
    if "static" in layers:
        paths: tuple[str, ...] = (
            str(step / "src"),
            str(step / "tests"),
            str(step / "examples"),
        )
        if not separate_modules:
            paths += tuple(map(str, (*tool_sources(root), *_tool_tests(root))))
        checks.extend(
            [
                Check("lint", "static", (host, "-m", "ruff", "check", *paths)),
                Check(
                    "format", "static", (host, "-m", "ruff", "format", "--diff", *paths)
                ),
            ]
        )
    if "docs" in layers:
        checks.append(
            Check(
                "api_preflight",
                "docs",
                (
                    host,
                    "-m",
                    "forge_dev_tools.docs_cli",
                    str(step),
                    str(output / "docs"),
                ),
            )
        )
        contract_test = step / "tests/integration/test_docs_contract.py"
        if contract_test.is_file():
            checks.append(
                Check(
                    "api_contract",
                    "docs",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        str(contract_test),
                        f"--junitxml={tests / 'docs-contract.xml'}",
                    ),
                    ("api_preflight",),
                )
            )
    overlap_clean = "integration" in layers
    clean_env = Check(
        "clean_env", "setup", (host, "-m", "venv", str(clean)), overlap=overlap_clean
    )
    clean_install = Check(
        "clean_install",
        "setup",
        (python_executable(clean), "-I", "-m", "pip", "install", str(step))
        if source_tooling
        else (python_executable(clean), "-m", "pip", "install", str(step)),
        ("clean_env", "dev_install"),
        overlap=overlap_clean,
    )
    if fast_source:
        checks.append(Check("versions", "setup", (python, "-m", "pip", "freeze")))
    elif set(layers) & {"static", "unit", "integration", "backend"}:
        checks.append(Check("dev_env", "setup", (host, "-m", "venv", str(dev))))
        if overlap_clean:
            checks.append(clean_env)
        checks.extend(
            [
                Check(
                    "dev_install",
                    "setup",
                    (
                        python,
                        "-I",
                        str(
                            root / "modules/common/src/forge_dev_tools/source_setup.py"
                        ),
                        "--product",
                        str(step),
                        *map(str, _tool_packages(root)),
                    )
                    if source_tooling
                    else (
                        python,
                        "-m",
                        "pip",
                        "install",
                        str(step),
                        *map(str, _tool_packages(root)),
                    ),
                    ("dev_env",),
                ),
                Check(
                    "versions",
                    "setup",
                    (python, "-m", "pip", "freeze"),
                    ("dev_install",),
                ),
            ]
        )
        if overlap_clean:
            # Both installations may write to the snapshot's setuptools metadata.
            # Prepare the second venv concurrently, not two builds of one source.
            checks.append(clean_install)
    if "static" in layers:
        checks.extend(
            [
                Check(
                    "types",
                    "static",
                    (
                        python,
                        "-m",
                        "mypy",
                        *(
                            ("--explicit-package-bases",)
                            if (root / "modules/build").is_dir()
                            else ()
                        ),
                        str(step / "src"),
                        *(() if separate_modules else map(str, tool_sources(root))),
                    ),
                    dev_needs,
                ),
                Check(
                    "architecture",
                    "static",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        str(step / "tests/static"),
                        f"--junitxml={tests / 'static.xml'}",
                    ),
                ),
            ]
        )
        if aggregate_tooling:
            checks.append(
                Check(
                    "tooling_tests",
                    "static",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        *(str(package / "tests") for package in _tool_packages(root)),
                        f"--ignore={_api_test_path(root)}",
                        f"--junitxml={tests / 'tooling.xml'}",
                    ),
                    # Use the existing background worker for independent source
                    # tests; runtime_health still requires tooling success.
                    overlap=(step == root and (root / "modules/build").is_dir()),
                )
            )
        checks.extend(_api_checks(root, step, tests, stop))
    if {"static", "backend"} & set(layers) and test_config_path(
        step, "composition.yml"
    ).is_file():
        checks.append(
            Check(
                "composition_contract",
                "static" if "static" in layers else "backend",
                (
                    host,
                    "-m",
                    "forge_dev_tools.composition",
                    "validate",
                    str(step),
                    str(output),
                ),
            )
        )
    if "unit" in layers:
        checks.append(
            Check(
                "unit",
                "unit",
                (
                    python,
                    "-m",
                    "pytest",
                    *stop,
                    "-p",
                    "forge_dev_tools.verification_collection",
                    str(step / "tests/unit"),
                    f"--cov={package_name(step)}",
                    f"--cov-report=xml:{tests / 'coverage.xml'}",
                    f"--junitxml={tests / 'unit.xml'}",
                ),
                dev_needs,
            )
        )
    if "static" in layers and layered(step):
        checks.append(
            Check(
                "test_contracts",
                "static",
                (
                    host,
                    "-m",
                    "forge_dev_tools.test_layout",
                    str(step),
                    str(tests / "review-inventory.json"),
                ),
            )
        )
    if "integration" in layers:
        checks.append(
            Check(
                "integration",
                "integration",
                (
                    python,
                    "-m",
                    "pytest",
                    *stop,
                    "-p",
                    "forge_dev_tools.verification_collection",
                    str(step / "tests/integration"),
                    *(
                        f"--ignore={path}"
                        for path in native_roots(step)
                        if layered(step)
                    ),
                    f"--ignore={step / 'tests/integration/test_docs.py'}",
                    f"--ignore={step / 'tests/integration/test_docs_contract.py'}",
                    f"--junitxml={tests / 'integration.xml'}",
                ),
                ("dev_install", "clean_install"),
            )
        )
    if "integration" in layers and (step / "api/modeling").is_dir():
        checks.append(
            Check(
                "api_examples",
                "integration",
                (
                    host,
                    "-m",
                    "forge_dev_tools.contract_examples",
                    str(step),
                    str(output),
                    python_executable(clean),
                ),
                ("clean_install",),
            )
        )
    if "backend" in layers:
        # Do not initialize CAD when a required cheap source check has failed.
        preconditions = tuple(
            check.name
            for check in checks
            if check.name
            in {
                "lint",
                "format",
                "api_preflight",
                "api_contract",
                "active_api_contract",
                "architecture",
                "tooling_tests",
                "types",
                "unit",
                "integration",
                "api_examples",
                "composition_contract",
                "test_contracts",
                "dev_install",
            }
        )
        checks.extend(
            [
                Check(
                    "runtime_health",
                    "setup",
                    (
                        host,
                        "-m",
                        "forge_dev_tools.runtime",
                        str(step),
                        str(output),
                        "--cache",
                        str(runtime_cache),
                    ),
                    preconditions,
                ),
                Check(
                    "backend",
                    "backend",
                    (
                        python,
                        "-m",
                        "pytest",
                        *stop,
                        "-v",
                        "-p",
                        "forge_dev_tools.model_collections",
                        "-p",
                        "forge_dev_tools.verification_collection",
                        *map(str, native_roots(step)),
                        f"--junitxml={tests / 'backend.xml'}",
                    ),
                    ("dev_install", "runtime_health"),
                ),
            ]
        )
    if "backend" in layers and test_config_path(step, "composition.yml").is_file():
        checks.append(
            Check(
                "composition_evidence",
                "backend",
                (
                    host,
                    "-m",
                    "forge_dev_tools.composition",
                    "collect",
                    str(step),
                    str(output),
                ),
                ("runtime_health",),
            )
        )
    if "docs" in layers and (
        complete_docs or "integration" in layers or "backend" in layers
    ):
        # Regenerate from observed artifacts, never from preflight placeholders.
        checks.append(
            Check(
                "api_generate",
                "docs",
                (
                    host,
                    "-m",
                    "forge_dev_tools.docs_cli",
                    str(step),
                    str(output / "docs"),
                ),
                ("api_preflight",),
            )
        )
        if complete_docs:
            checks.append(
                Check(
                    "api_validate",
                    "docs",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        str(step / "tests/integration/test_docs.py"),
                        f"--junitxml={tests / 'docs.xml'}",
                    ),
                    ("api_generate",),
                )
            )
    return _ordered_checks(checks, layers) if ordered else checks


def describe_checks(checks: list[Check]) -> dict[str, dict[str, Any]]:
    """Record the exact order, prerequisites and overlap policy."""
    return {
        check.name: {
            "layer": check.layer,
            "needs": list(check.needs),
            "overlap": check.overlap,
        }
        for check in checks
    }


def tool_sources(root: Path) -> tuple[Path, ...]:
    """Return source roots for the full static tooling audit."""
    return tuple(
        package / "src" for package in _tool_packages(root, include_publication=True)
    )


def python_executable(path: Path) -> str:
    """Resolve the interpreter path within a virtual environment."""
    return str(path / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))


def _ordered_checks(checks: list[Check], layers: list[str]) -> list[Check]:
    """Apply layer priority without moving setup or final evidence past consumers."""
    final_names = {"api_generate", "api_validate"}
    setup = [
        check
        for check in checks
        if check.layer == "setup" and check.name != "runtime_health"
    ]
    final = [check for check in checks if check.name in final_names]
    plan: list[Check] = []
    for layer in layers:
        group = [
            check
            for check in checks
            if check.name not in final_names
            and (
                check.layer == layer
                or (layer == "backend" and check.name == "runtime_health")
            )
        ]
        if setup and layer != "docs":
            # Keep inexpensive lint/format before installation when static leads.
            if layer == "static":
                early = [c for c in group if c.name in {"lint", "format"}]
                plan.extend(early)
                group = [c for c in group if c not in early]
            plan.extend(setup)
            setup = []
        plan.extend(group)
    return [*plan, *setup, *final]


def _tool_packages(
    root: Path, *, include_publication: bool = False
) -> tuple[Path, ...]:
    """Resolve qualification owners; retain legacy and full static audit scope."""
    if not (root / "modules/build").is_dir():
        return (root / "tools",)
    packages = qualification_packages(root)
    if include_publication:
        packages += (root / "modules/archive", root / "modules/pages")
    return packages


def _tool_tests(root: Path) -> tuple[Path, ...]:
    return tuple(
        package / "tests" for package in _tool_packages(root, include_publication=True)
    )


def _api_test_path(root: Path) -> Path:
    if (root / "modules/build").is_dir():
        return root / "modules/documentation/tests/test_api_contracts.py"
    return root / "tools/tests/test_api_contracts.py"


def _api_checks(
    root: Path,
    step: Path,
    tests: Path,
    stop: tuple[str, ...],
) -> list[Check]:
    """Validate only the selected snapshot; history is separate maintenance."""
    module = _api_test_path(root)
    command = (sys.executable, "-m", "pytest", *stop)
    checks = []

    def node(owner: Path) -> str:
        return f"{module}::test_real_contracts_and_bindings[{step_name(owner)}]"

    if (step / "api/modeling").is_dir():
        checks.append(
            Check(
                "active_api_contract",
                "static",
                (
                    *command,
                    node(step),
                    f"--junitxml={tests / 'api-active.xml'}",
                ),
            )
        )
    return checks

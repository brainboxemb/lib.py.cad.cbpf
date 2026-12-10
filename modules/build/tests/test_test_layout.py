"""Prove opt-in native integration separation and code review contracts."""

import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import pytest

from forge_dev_tools.native_parallel import verify_junit
from forge_dev_tools.qualification_plan import build_checks
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.test_layout import native_roots, review_inventory

_BODY = '''"""Owned behavior of this test module."""


def test_contract():
    """Verify one observable result.

    Given: A known input.
    When: The owning operation runs.
    Then: The independently expected result is observed.
    """
    assert 2 + 2 == 4
'''


@pytest.fixture
def snapshot(tmp_path):
    step = tmp_path / "step0081"
    inventory = {
        "schema": 2,
        "primary": ["test_adapter.py", "test_public.py"],
        "extended": ["test_consumer.py"],
        "retired": ["test_old.py"],
    }
    folders = (
        "backend/solidcraft",
        "forge",
        "extended",
        "retired",
    )
    files = ("test_adapter.py", "test_public.py", "test_consumer.py", "test_old.py")
    for folder, name in zip(folders, files, strict=True):
        target = step / "tests/integration" / folder
        target.mkdir(parents=True)
        (target / name).write_text(_BODY)
    (step / "qualification.yml").write_text(json.dumps(inventory))
    (step / "pyproject.toml").write_text("[tool.pytest.ini_options]\n")
    (step / "tests/integration/test_source.py").write_text(_BODY)
    return step, inventory


def test_current_qualification_inventory_has_same_scope(snapshot):
    step, _ = snapshot
    expected_scope = load_scope(step)
    expected_review = review_inventory(step)
    (step / "qualification.yml").rename(step / "tests/qualification.yml")
    assert load_scope(step) == expected_scope
    assert review_inventory(step) == expected_review


def test_review_inventory_records_owners_and_source(snapshot):
    step, _ = snapshot
    rows = review_inventory(step)
    assert [row["owner"] for row in rows] == [
        "backend",
        "forge",
        "extended",
        "integration.legacy",
    ]
    assert [row["scope"] for row in rows] == [
        "primary",
        "primary",
        "extended",
        "source",
    ]
    assert all(row["line"] == 4 for row in rows)
    assert all("Then:" in row["contract"] for row in rows)
    assert rows[-1]["documentation_status"] == "legacy-pending"
    assert rows[0]["source"] == "tests/integration/backend/solidcraft/test_adapter.py"


@pytest.mark.parametrize(
    "forbidden",
    [
        "from forge import Box",
        "from forge.forge import Forge",
        "import forge.frontend.sketch",
        "from forge.model_loader import load",
    ],
)
def test_backend_contract_rejects_cross_layer_import(snapshot, forbidden):
    step, _ = snapshot
    path = native_roots(step)[0] / "test_adapter.py"
    path.write_text(_BODY + "\n" + forbidden + "\n")
    with pytest.raises(ValueError, match="crosses frontend/engine"):
        review_inventory(step)


def test_missing_contract_fails(snapshot):
    step, _ = snapshot
    path = native_roots(step)[1] / "test_public.py"
    path.write_text(_BODY.replace("Then:", "Note:"))
    with pytest.raises(ValueError, match="Missing or repeated Then contract"):
        review_inventory(step)


def test_scope_rejects_wrong_directory_and_duplicate_module(snapshot):
    step, inventory = snapshot
    inventory["primary"].append(inventory["extended"].pop())
    inventory["extended"].append(inventory["primary"].pop(0))
    (step / "qualification.yml").write_text(json.dumps(inventory))
    with pytest.raises(ValueError, match="directory and qualification scope"):
        load_scope(step)
    (native_roots(step)[1] / "test_adapter.py").write_text(_BODY)
    with pytest.raises(ValueError, match="Ambiguous"):
        load_scope(step)


@pytest.mark.parametrize(
    ("scope", "count"), [("primary", 2), ("extended", 1), ("all", 3)]
)
def test_real_pytest_collection_retains_exact_layout_inventory(
    snapshot, tmp_path, scope, count
):
    step, _ = snapshot
    output = tmp_path / "evidence"
    (output / "tests").mkdir(parents=True)
    env = {
        **os.environ,
        "FORGE_STEP": str(step),
        "FORGE_EVIDENCE": str(output),
        "FORGE_NATIVE_SCOPE": scope,
        "FORGE_MODEL_PLAN": json.dumps({"requested": [], "effective": []}),
    }
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.model_collections",
            *map(str, native_roots(step)),
            f"--junitxml={output / 'tests/backend.xml'}",
            "-q",
        ],
        env=env,
        cwd=step,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((output / "tests/model-selection.json").read_text())
    assert len(report["collected"]) == 4
    assert len(report["selected"]) == count
    assert len(report["retired"]) == 1
    assert all("test_source" not in node for node in report["collected"])
    verify_junit(
        ET.parse(output / "tests/backend.xml").getroot(), set(report["selected"])
    )


def test_runner_separates_source_and_native_and_requires_review(snapshot, tmp_path):
    step, _ = snapshot
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "integration", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    by_name = {check.name: check for check in checks}
    assert "test_contracts" in by_name["runtime_health"].needs
    for root in native_roots(step):
        assert f"--ignore={root}" in by_name["integration"].command
        assert str(root) in by_name["backend"].command
    assert "test_layout" in by_name["test_contracts"].command[2]


@pytest.mark.parametrize(
    ("owner", "statement", "error"),
    [
        ("backend", "from forge import Box", "Backend test crosses"),
        ("frontend", "from forge.backend import Backend", "Frontend test crosses"),
        ("ir", "from forge.frontend import Box", "IR test crosses"),
        ("engine", "from forge.backend import solidcraft", "Engine test crosses"),
        ("engine", "from forge import Box", "Engine test crosses"),
        ("shared", "from forge.ir import BoxIR", "Shared test crosses"),
    ],
)
def test_owned_source_unit_rejects_wrong_layer(snapshot, owner, statement, error):
    step, _ = snapshot
    target = step / "tests/unit" / owner / "test_owned.py"
    target.parent.mkdir(parents=True)
    target.write_text(_BODY + "\n" + statement + "\n")
    with pytest.raises(ValueError, match=error):
        review_inventory(step)


def test_source_review_includes_pending_legacy_and_documented_owners(snapshot):
    step, _ = snapshot
    paths = (
        "unit/backend/test_owned.py",
        "unit/engine/test_engine.py",
        "unit/ir/test_ir.py",
        "unit/frontend/test_frontend.py",
        "unit/shared/test_shared.py",
        "integration/source/test_cli.py",
    )
    for relative in paths:
        path = step / "tests" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_BODY)
    legacy = step / "tests/unit/test_old.py"
    legacy.write_text("class TestOld:\n    def test_existing(self):\n        pass\n")
    rows = review_inventory(step)
    by_source = {row["source"]: row for row in rows}
    for relative in paths:
        row = by_source[f"tests/{relative}"]
        assert row["documentation_status"] == "documented"
        assert row["scope"] == "source"
    assert by_source["tests/unit/test_old.py"]["test"] == "TestOld.test_existing"
    assert (
        by_source["tests/unit/test_old.py"]["documentation_status"] == "legacy-pending"
    )


@pytest.mark.parametrize(
    "contract",
    [
        _BODY.replace("Given: A known input.", "Given:"),
        _BODY.replace(
            "Given: A known input.", "Given: A known input.\n    Given: Again."
        ),
        _BODY.replace(
            "Given: A known input.\n    When: The owning operation runs.",
            "When: The owning operation runs.\n    Given: A known input.",
        ),
    ],
)
def test_source_review_rejects_empty_repeated_or_unordered_contract(snapshot, contract):
    step, _ = snapshot
    target = step / "tests/integration/source/test_cli.py"
    target.parent.mkdir()
    target.write_text(contract)
    with pytest.raises(ValueError, match="contract"):
        review_inventory(step)


@pytest.mark.parametrize("folder", ["unit/unowned", "integration/unowned"])
def test_unowned_source_directories_cannot_escape_inventory(snapshot, folder):
    step, _ = snapshot
    target = step / "tests" / folder / "test_unknown.py"
    target.parent.mkdir(parents=True)
    target.write_text(_BODY)
    with pytest.raises(ValueError, match="Unknown .* test owner"):
        review_inventory(step)


def test_legacy_native_inventory_is_explicit_and_never_waives_execution(snapshot):
    step, inventory = snapshot
    legacy = step / "tests/native_legacy"
    legacy.mkdir()
    path = legacy / "test_old_primary.py"
    path.write_text("def test_existing():\n    assert True\n")
    inventory["primary"].append(path.name)
    (step / "qualification.yml").write_text(json.dumps(inventory))
    with pytest.raises(ValueError, match="Legacy migration inventory"):
        load_scope(step)
    inventory["legacy"] = [path.name]
    (step / "qualification.yml").write_text(json.dumps(inventory))
    assert path.name in load_scope(step)["primary"]
    row = next(row for row in review_inventory(step) if row["owner"] == "native.legacy")
    assert row["documentation_status"] == "legacy-pending"
    assert row["scope"] == "primary"


def test_source_feedback_reuses_tools_and_keeps_source_contracts(snapshot, tmp_path):
    step, _ = snapshot
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "unit", "docs"],
        tmp_path / "dev",
        tmp_path / "clean",
        "fail-fast",
        tmp_path / "runtime",
        complete_docs=False,
        fast_source=True,
        aggregate_tooling=False,
    )
    plan = {check.name: check for check in checks}
    assert {
        "lint",
        "format",
        "types",
        "architecture",
        "unit",
        "test_contracts",
        "api_preflight",
    } <= plan.keys()
    assert (
        not {
            "dev_env",
            "dev_install",
            "clean_install",
            "tooling_tests",
            "runtime_health",
            "backend",
            "api_validate",
        }
        & plan.keys()
    )
    for name in ("types", "unit"):
        assert plan[name].command[0] == sys.executable
        assert not plan[name].needs


def test_full_qualification_retains_isolated_install_and_aggregate_tools(
    snapshot, tmp_path
):
    step, _ = snapshot
    checks = build_checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "unit", "integration", "docs", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    plan = {check.name: check for check in checks}
    assert {
        "dev_env",
        "dev_install",
        "clean_install",
        "tooling_tests",
        "runtime_health",
        "backend",
        "api_validate",
    } <= plan.keys()
    assert "tooling_tests" in plan["runtime_health"].needs
    assert plan["unit"].needs == ("dev_install",)

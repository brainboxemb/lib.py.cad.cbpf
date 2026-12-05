"""Primary and extended qualification must never silently omit primary proof."""

import json
import os
import subprocess
import sys

import pytest

from forge_dev_tools.qualification_scope import load_scope, proof_scope


@pytest.fixture
def snapshot(tmp_path):
    step = tmp_path / "step0001"
    (step / "tests/backend").mkdir(parents=True)
    for name in ("core", "consumer", "mitcad"):
        (step / f"tests/backend/test_{name}.py").write_text(
            f"def test_{name}():\n    assert True\n"
        )
    inventory = {
        "schema": 1,
        "primary": ["test_core.py"],
        "extended": ["test_consumer.py"],
        "retired": ["test_mitcad.py"],
    }
    (step / "qualification.yml").write_text(json.dumps(inventory))
    return step, inventory


@pytest.mark.parametrize(
    ("scope", "expected"), [("primary", 1), ("extended", 1), ("all", 2)]
)
def test_scopes_execute_exact_partition(snapshot, tmp_path, scope, expected):
    step, _ = snapshot
    output = tmp_path / "evidence"
    (output / "tests").mkdir(parents=True)
    env = {
        **os.environ,
        "FORGE_STEP": str(step),
        "FORGE_EVIDENCE": str(output),
        "FORGE_NATIVE_SCOPE": scope,
        "FORGE_MODEL_PLAN": json.dumps(
            {"requested": [], "effective": [], "reason": "", "escalation": ""}
        ),
    }
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.model_collections",
            str(step / "tests/backend"),
            "-q",
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((output / "tests/model-selection.json").read_text())
    assert len(report["collected"]) == 3
    assert len(report["selected"]) == expected
    assert len(report["retired"]) == 1
    assert "test_mitcad" in report["retired"][0]
    assert set(report["selected"]).isdisjoint(report["omitted"])
    if scope == "primary":
        assert "test_core" in report["selected"][0]
    elif scope == "extended":
        assert "test_consumer" in report["selected"][0]


def test_inventory_rejects_missing_overlapping_and_retired_proofs(snapshot):
    step, data = snapshot
    inventory = load_scope(step)
    assert inventory is not None
    proof = {"tests": ["tests.backend.test_core::test_core"]}
    assert proof_scope(inventory, proof) == "primary"
    with pytest.raises(ValueError, match="crosses scopes"):
        proof_scope(inventory, {"tests": ["tests.backend.test_mitcad::test_mitcad"]})
    data["extended"].append("test_core.py")
    (step / "qualification.yml").write_text(json.dumps(data))
    with pytest.raises(ValueError, match="overlapping"):
        load_scope(step)
    data["extended"].remove("test_core.py")
    (step / "qualification.yml").write_text(json.dumps(data))
    (step / "tests/backend/test_new.py").touch()
    with pytest.raises(ValueError, match="Unmapped"):
        load_scope(step)

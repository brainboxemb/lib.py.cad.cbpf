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


@pytest.mark.parametrize(
    ("scope", "requested", "effective", "expected", "unavailable"),
    [
        ("primary", ["consumer"], True, [], ["consumer"]),
        ("primary", ["retired"], True, [], ["retired"]),
        ("primary", ["core", "consumer"], True, [], ["consumer"]),
        ("primary", ["consumer", "retired"], True, [], ["consumer", "retired"]),
        ("primary", ["core"], True, ["core", "smoke"], []),
        ("primary", ["primary-smoke"], True, ["core", "smoke"], []),
        ("primary", ["mixed"], True, ["core", "smoke"], []),
        ("primary", [], False, ["core", "smoke"], []),
        ("extended", ["consumer"], True, ["consumer"], []),
        ("all", ["consumer"], True, ["consumer", "core", "smoke"], []),
        ("all", ["retired"], True, [], ["retired"]),
        ("all", [], False, ["consumer", "core", "smoke"], []),
        ("legacy", ["consumer"], True, ["consumer", "core", "smoke"], []),
        ("primary", ["consumer"], False, ["core", "smoke"], []),
    ],
)
def test_requested_groups_must_have_eligible_cases(
    snapshot, tmp_path, scope, requested, effective, expected, unavailable
):
    """Reject an empty requested group, not a valid request for a smoke group."""
    step, inventory = snapshot
    (step / "tests/backend/test_smoke.py").write_text(
        "def test_smoke():\n    assert True\n"
    )
    inventory["primary"].append("test_smoke.py")
    (step / "qualification.yml").write_text(json.dumps(inventory))
    groups = {
        "core": ["test_core.py"],
        "primary-smoke": ["test_smoke.py"],
        "consumer": ["test_consumer.py"],
        "retired": ["test_mitcad.py"],
        "mixed": ["test_core.py", "test_consumer.py"],
    }
    (step / "model-collections.yml").write_text(
        json.dumps({"schema": 1, "collections": groups, "dependencies": {}})
    )
    output = tmp_path / "evidence"
    (output / "tests").mkdir(parents=True)
    env = {
        **os.environ,
        "FORGE_STEP": str(step),
        "FORGE_EVIDENCE": str(output),
        "FORGE_NATIVE_SCOPE": scope,
        "FORGE_MODEL_PLAN": json.dumps(
            {
                "requested": requested,
                "effective": (
                    sorted(set(requested) | {"core", "primary-smoke"})
                    if effective
                    else []
                ),
                "reason": "explicit regression request",
                "escalation": "" if effective else "Full qualification",
            }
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
    path = output / "tests/model-selection.json"
    if unavailable:
        assert result.returncode == pytest.ExitCode.USAGE_ERROR, (
            result.stdout + result.stderr
        )
        assert (
            f"Requested model collections have no tests in {scope} scope: "
            f"{unavailable}" in result.stderr
        )
        assert not path.exists()
        return

    assert result.returncode == pytest.ExitCode.OK, result.stdout + result.stderr
    report = json.loads(path.read_text())
    nodes = {
        f"step0001/tests/backend/test_{name}.py::test_{name}"
        for name in ("core", "consumer", "mitcad", "smoke")
    }
    selected = {
        f"step0001/tests/backend/test_{name}.py::test_{name}" for name in expected
    }
    assert set(report["collected"]) == nodes
    assert set(report["selected"]) == selected
    assert set(report["omitted"]) == nodes - selected
    assert len(report["selected"]) == len(selected)
    assert report["requested"] == requested
    assert report["retired"] == [
        "step0001/tests/backend/test_mitcad.py::test_mitcad"
    ]

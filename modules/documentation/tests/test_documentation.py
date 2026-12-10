import json
from pathlib import Path

import pytest

from forge_dev_tools.documentation import generate
from forge_dev_tools.modeling_api import api_metadata_path


@pytest.mark.parametrize(
    ("execution_id", "verification_id", "verification_result", "expected"),
    [
        ("execution-1", "execution-1", "passed", "observed"),
        ("execution-1", "execution-2", "passed", "not verified"),
        ("execution-1", "execution-1", "failed", "not verified"),
        (None, None, "passed", "not verified"),
    ],
)
@pytest.mark.parametrize("historical", [True, False])
def test_backend_evidence_before_docs_directory_exists(
    tmp_path: Path,
    execution_id: str | None,
    verification_id: str | None,
    verification_result: str,
    expected: str,
    historical: bool,
) -> None:
    step = tmp_path / "step"
    package = step / "src/forge"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text(
        'class Box:\n    """A box."""\n\n__all__ = ["Box"]\n',
        encoding="utf-8",
    )
    (package / "ir.py").write_text("__all__ = []\n", encoding="utf-8")
    (package / "forge.py").write_text("__all__ = []\n", encoding="utf-8")
    concepts = step / ("api-concepts.yml" if historical else "api/api-concepts.yml")
    concepts.parent.mkdir(exist_ok=True)
    concepts.write_text(
        "symbols:\n"
        "  forge.Box:\n"
        "    concept: primitives.box\n"
        "    group: Primitives\n"
        "    execution_evidence: ../examples/execution.json\n"
        "    verification_evidence: ../examples/verification.json\n",
        encoding="utf-8",
    )
    output = tmp_path / "build/docs"
    evidence = output.parent / "examples"
    evidence.mkdir(parents=True)
    (evidence / "execution.json").write_text(
        json.dumps({"status": "passed", "execution_id": execution_id}),
        encoding="utf-8",
    )
    (evidence / "verification.json").write_text(
        json.dumps({"result": verification_result, "execution_id": verification_id}),
        encoding="utf-8",
    )
    assert not output.exists()
    generate(step, output)
    inventory = json.loads((output / "api.json").read_text(encoding="utf-8"))
    assert inventory["symbols"][0]["backend_execution"] == expected
    assert f"Backend execution: {expected}." in (output / "concepts.md").read_text(
        encoding="utf-8"
    )


@pytest.mark.parametrize(
    ("trace_id", "simulated", "expected"),
    [
        ("stub-1", True, "simulated"),
        ("other", True, "not verified"),
        ("stub-1", False, "not verified"),
    ],
)
def test_stub_evidence_is_not_geometry_verification(
    tmp_path: Path, trace_id: str, simulated: bool, expected: str
) -> None:
    step = tmp_path / "step"
    package = step / "src/forge"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text(
        'class Box:\n    """A box."""\n\n__all__ = ["Box"]\n',
        encoding="utf-8",
    )
    (package / "ir.py").write_text("__all__ = []\n", encoding="utf-8")
    (package / "forge.py").write_text("__all__ = []\n", encoding="utf-8")
    (step / "api-concepts.yml").write_text(
        "symbols:\n"
        "  forge.Box:\n"
        "    concept: primitives.box\n"
        "    group: Primitives\n"
        "    stub_evidence: ../examples/execution.json\n",
        encoding="utf-8",
    )
    output = tmp_path / "build/docs"
    evidence = output.parent / "examples"
    evidence.mkdir(parents=True)
    (evidence / "execution.json").write_text(
        json.dumps(
            {
                "backend": "stub",
                "status": "passed",
                "execution_id": "stub-1",
                "simulated": simulated,
                "trace": [
                    {
                        "operation": "execute",
                        "simulated": True,
                        "result": {"execution_id": trace_id, "backend": "stub"},
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    generate(step, output)
    inventory = json.loads((output / "api.json").read_text(encoding="utf-8"))
    assert inventory["symbols"][0]["stub_execution"] == expected
    assert inventory["symbols"][0]["backend_execution"] == "not present"


@pytest.mark.parametrize("name", ["api-bindings.yml", "api-concepts.yml"])
def test_api_metadata_has_one_authority(tmp_path: Path, name: str) -> None:
    current = tmp_path / "api" / name
    legacy = tmp_path / name
    assert api_metadata_path(tmp_path, name) == current
    legacy.write_text("schema: 1\n")
    assert api_metadata_path(tmp_path, name) == legacy
    current.parent.mkdir()
    current.write_bytes(legacy.read_bytes())
    with pytest.raises(ValueError, match="Mixed current and historical API metadata"):
        api_metadata_path(tmp_path, name)
    legacy.unlink()
    assert api_metadata_path(tmp_path, name) == current

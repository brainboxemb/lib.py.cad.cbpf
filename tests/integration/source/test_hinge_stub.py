"""Scripted end-to-end Hinge binding; no native geometry claims."""

import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.forge import Forge

EXAMPLES = Path(__file__).resolve().parents[3] / "examples"


@pytest.mark.parametrize("case", ["hinge", "hinge_linked"])
@pytest.mark.parametrize("form", ["local", "imported", "explicit"])
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-STUB", id="TEST-HINGE-STUB")
def test_hinge_source_to_stub(case, form, tmp_path):
    """Given: The original leaf geometry and independent wire expectations.
    When: Load and execute the public model with the real scripted transport.
    Then: Bind the exact native endpoints, grounding and persistent relationship.
    """
    folder = EXAMPLES / case
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge = Forge()
    forge.configure_backend(backend)
    expected = json.loads((folder / "expected-ir.yml").read_text())
    source_path = folder / "model.py"
    if form == "imported":
        definition, separator, root = source_path.read_text().partition("\n\nleaf_a =")
        assert separator
        (tmp_path / "HingeLeaf.py").write_text(definition + "\n")
        source_path = tmp_path / "model.py"
        source_path.write_text("from HingeLeaf import HingeLeaf\n\nleaf_a =" + root)
        forge.set_import_paths([str(tmp_path)])
    elif form == "explicit":
        source = source_path.read_text()
        frame = "AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))"
        source = source.replace('parent="hinge_axis"', f"parent={frame}")
        source = source.replace('child="hinge_axis"', f"child={frame}")
        source_path = tmp_path / "model.py"
        source_path.write_text(source)
        for key in ("parent_anchor", "child_anchor"):
            expected["objects"][-1][key] = {
                "origin": [0, 33, 4],
                "z": [-1, 0, 0],
                "x": [0, 0, -1],
            }
    model = forge.load_file_model(source_path)
    assert model.to_dict() == expected
    with forge:
        result = forge.execute(model)
    linked = case == "hinge_linked"
    assert result.simulated
    assert result.created_bodies == (("LeafA",) if linked else ("LeafA", "LeafB"))
    assert [part.occurrence for part in result.created_components] == (
        [31] if linked else [31, 43]
    )
    assert result.created_components[0].grounded
    if linked:
        (copy,) = result.created_occurrences
        assert (copy.component, copy.occurrence) == (17, 43)
    else:
        assert not result.created_components[1].grounded
    requests = [item["request"] for item in backend.trace if "request" in item]
    assert requests == [item["request"] for item in fixture]
    commands = [command.to_dict() for command in backend.last_commands]
    assert [item["command"] for item in commands[-4:]] == [
        "occurrence.ground",
        "occurrence.ground",
        "joint.create",
        "joint.inspect",
    ]
    assert not any(item["command"] == "occurrence.move" for item in commands)

    if form == "local":
        output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / f"stub_{case}"
        output.mkdir(parents=True, exist_ok=True)
        (output / "execution.json").write_text(
            json.dumps(
                {
                    **asdict(result),
                    "status": "passed",
                    "connector": "stub",
                    "fixture": f"examples/{case}/connector-fixture.json",
                    "trace": backend.trace,
                    "translated_commands": commands,
                },
                indent=2,
            ),
            encoding="utf-8",
        )

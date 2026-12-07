"""Public native Text2D qualification."""

import json
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from cbpf import Box, Faces, Parameter, Sketch, Text2D
from cbpf.backend.core.transport import ProcessConnector
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("cut", [False, True])
def test_native_editable_text_and_counters(cut):
    output, command = _runtime("text2d_cut" if cut else "text2d_parameterized")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    plate = Box(60, 40, 10, name="Plate")
    with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
        Text2D("IO", height=Parameter("letter_height_mm", 6)).move(
            x=Parameter("letter_x_mm", -10), y=-3
        )
    body = plate - sketch.extrude(-1) if cut else plate + sketch.extrude(1)
    model = ModelIR((body.to_ir(),))
    if not cut:
        _probe_font_scope(output, command, model)
    with forge:
        result = forge.execute(model)
        _check(forge, backend, 6, -10, cut)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _check(fresh, reopened, 6, -10, cut)
        for name, value in (("letter_height_mm", 8), ("letter_x_mm", -5)):
            response = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        _check(fresh, reopened, 8, -5, cut)
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def test_documented_text_example():
    output, command = _runtime("text2d")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    folder = Path(__file__).resolve().parents[2] / "examples/text2d"
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(model)
        _check(forge, backend, 6, -10, False)
        measured = forge.measure()
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in measured],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _check(forge, backend, height, x, cut):
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    sketch = _query(backend, "sketch.inspect", {"sketch": "Label"})
    (link,) = [item for item in sketch["links"] if item["kind"] == "text"]
    assert link["source"]["font"] == "DejaVu Sans Bold"
    assert link["source"]["height"] == pytest.approx(height)
    assert link["source"]["at"] == pytest.approx((x, -3))
    profiles = sketch["profiles"]
    holes = {frozenset(hole) for profile in profiles for hole in profile["holes"]}
    regions = [
        profile for profile in profiles if frozenset(profile["curves"]) not in holes
    ]
    assert len(regions) == 2 and len(holes) == 1
    area = 30.9410358408 * (height / 6) ** 2
    assert sum(region["area_mm2"] for region in regions) == pytest.approx(
        area, rel=1e-5
    )
    assert body.volume_mm3 == pytest.approx(24000 + (-area if cut else area))
    (letter,) = [region for region in regions if not region["holes"]]
    (counter,) = [
        profile for profile in profiles if frozenset(profile["curves"]) in holes
    ]
    points = [letter["centroid_sketch"], counter["centroid_sketch"]]
    hits = _query(
        backend,
        "view.pick",
        {
            "bodies": ["Plate"],
            "clouds": False,
            "rays": [{"origin": [px, py, 20], "dir": [0, 0, -1]} for px, py in points],
        },
    )["hits"]
    assert hits[0]["point"][2] == pytest.approx(4 if cut else 6)
    assert hits[1]["point"][2] == pytest.approx(5)


def _probe_font_scope(output, command, model):
    """Temporary S115 diagnostic: same geometry with a scoped font directory."""
    connector = ProcessConnector(
        (
            *command,
            "mcp",
            "--headless",
            "--allow-path",
            str(output),
            "--allow-path",
            "/usr/share/fonts",
        ),
        label="SolidCraft",
    )
    backend = SolidCraftBackend(connector=connector, workspace=output)
    probe = Forge()
    probe.configure_backend(backend)
    try:
        with probe:
            probe.execute(model)
            _check(probe, backend, 6, -10, False)
    except (ForgeError, AssertionError) as error:
        print(f"S115 FONT SCOPE PROBE failed: {error!r}")
    else:
        print("S115 FONT SCOPE PROBE passed: original font and geometry")
    finally:
        (output / "font-scope-probe.json").write_text(
            json.dumps(backend.trace, indent=2)
        )

"""Straight slots: exact native profiles, identity and saved-design edits."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import Parameter, SlotCenterPoint2D, SlotCenterToCenter2D, SlotOverall2D
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    "case,center_distance",
    [("center_to_center_slot", 20), ("overall_slot", 22), ("center_point_slot", 20)],
)
def test_straight_slot_examples(case, center_distance):
    output, command = _runtime(case)
    folder = Path(__file__).resolve().parents[2] / "examples" / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            80 * 80 * 5 - _area(center_distance, 8) * 5
        )
        inspected = _query(
            backend, "sketch.inspect", {"sketch": result.created_sketches[0]}
        )
        _check_curves(inspected)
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
                "bodies": [asdict(body)],
                "sketch": inspected,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.parametrize(
    "kind,constructor",
    [
        ("center_to_center", SlotCenterToCenter2D),
        ("overall", SlotOverall2D),
        ("center_point", SlotCenterPoint2D),
    ],
)
@pytest.mark.parametrize("vertical", [False, True])
def test_symbolic_slot_dimensions_after_reopen(kind, constructor, vertical):
    output, command = _runtime(f"{kind}_{vertical}_edit")
    length = Parameter("end_mm", 30)
    transverse = Parameter("offset_mm", 12)
    width = Parameter("width_mm", 8)
    start, end = (
        ((transverse, 10), (transverse, length))
        if vertical
        else (
            (10, transverse),
            (length, transverse),
        )
    )
    profile = constructor(start, end, width)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((profile.extrude(5).to_ir(),)))
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value, endpoint, offset, w in (
            ("width_mm", 10, 30, 12, 10),
            ("end_mm", 40, 40, 12, 10),
            ("offset_mm", 18, 40, 18, 10),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            span = endpoint - 10
            if kind == "overall":
                center_distance = span - w
                a, b = 10, endpoint
            elif kind == "center_point":
                center_distance = 2 * span
                a, b = 10 - span - w / 2, endpoint + w / 2
            else:
                center_distance = span
                a, b = 10 - w / 2, endpoint + w / 2
            low, high = (a, offset - w / 2, 0), (b, offset + w / 2, 5)
            if vertical:
                low, high = (low[1], low[0], 0), (high[1], high[0], 5)
            (body,) = fresh.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx(_area(center_distance, w) * 5)
            assert body.minimum == pytest.approx(low, abs=1e-6)
            assert body.maximum == pytest.approx(high, abs=1e-6)
        assert set(_table(reopened)) == {"end_mm", "offset_mm", "width_mm"}


@pytest.mark.parametrize("kind", ["center_to_center", "overall", "center_point"])
def test_direct_native_slot_dimensioned_probe(kind):
    output, command = _runtime("native_slot_probe_" + kind)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        _query(
            backend,
            "parameters.add",
            {"name": "width_mm", "expression": 8, "unit": "mm"},
        )
        sketch = _query(backend, "sketch.create", {"name": "Probe", "plane": "XY"})[
            "sketch"
        ]
        first, second = ("center", "end") if kind == "center_point" else ("p0", "p1")
        length = 40 if kind == "center_point" else 20
        drawn = _query(
            backend,
            "sketch.draw.dimensioned",
            {
                "command": f"sketch.slot.{kind}",
                "params": {
                    first: [10, 12],
                    second: [30, 12],
                    "width": "width_mm",
                    "connect": False,
                },
                "dimensions": {"length": length},
                "locate": True,
            },
        )
        before = _query(backend, "sketch.inspect", {"sketch": sketch})
        _query(backend, "sketch.finish", {})
        _query(backend, "solid.extrude", {"sketch": sketch, "distance": 5})
        changed = _query(
            backend, "parameters.change", {"name": "width_mm", "expression": 10}
        )
        after = _query(backend, "sketch.inspect", {"sketch": sketch})
        report = {"drawn": drawn, "before": before, "change": changed, "after": after}
        (output / "probe.json").write_text(json.dumps(report, indent=2))
        assert changed["errors"] == [], json.dumps(report)
        _check_curves(before)
        _check_curves(after)
        center_distance = length - 10 if kind == "overall" else length
        assert forge.measure()[0].volume_mm3 == pytest.approx(
            _area(center_distance, 10) * 5
        ), json.dumps(report)


def _check_curves(sketch):
    assert sketch["dof"] == 0
    assert sum(not curve.get("construction") for curve in sketch["curves"]) == 4
    assert any(curve.get("construction") for curve in sketch["curves"])


def _area(length, width):
    return length * width + math.pi * (width / 2) ** 2

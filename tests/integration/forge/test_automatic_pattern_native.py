"""Public S127 opt-in, with no explicit suppression statement."""

import math

import pytest


@pytest.mark.verifies("VER-SKPAT-AUTO-SAVED", id="TEST-SKPAT-AUTO-SAVED")
def test_automatic_pattern_saved_native_edits(
    native_case, forge_session, native_session, native_query
):
    """Given: A length-driven plate and separate mandatory and optional cuts.
    When: Author one opted-in linear row, save, reopen and edit length.
    Then: The exact cut switches and the independent closed volume is correct.
    """
    output, command = native_case("automatic_pattern_cut")
    source = """
from cbpf import Axis, Box, Circle2D, Faces, Parameter, Sketch, cadmath

length_mm = Parameter("length_mm", 250)
plate = Box(80, length_mm, 4)
with Sketch("Required", plane=plate.face(Faces.TOP)) as required:
    Circle2D(d=4).move(x=-20)
plate = plate - required.extrude(through_all=True)
with Sketch("Optional", plane=plate.face(Faces.TOP)) as optional:
    seed = Circle2D(d=4).move(x=20)
    count = cadmath.max(0, cadmath.floor((length_mm - 91.7) / 100) + 1)
    optional.linear_pattern(
        seed, count=count, spacing=100, direction=Axis.Y,
        alignment="center", auto_suppress=True,
    )
model = plate - optional.extrude(through_all=True)
"""
    design = output / "model.sc"
    query = native_query
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="automatic_pattern.py")
        assert [p.name for p in model.parameters] == ["length_mm"]
        execution = forge.execute(model)
        _, sketch = execution.created_sketches
        table = query(backend, "config.table", {})
        targets = [
            t["target"]["suppress"]
            for t in table["targets"]
            if "suppress" in t["target"]
        ]
        (cut,) = targets
        assert cut in execution.created_features
        _verify(backend, query, sketch, cut, 250, 2)
        forge.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(design)})
        _verify(backend, query, sketch, cut, 250, 2)
        for length, count in (
            (50, 0),
            (150, 1),
            (350, 3),
            (91.6, 0),
            (91.7, 1),
            (91.8, 1),
        ):
            edit = query(
                backend,
                "parameters.change",
                {"name": "length_mm", "expression": f"{length} mm"},
            )
            assert edit["errors"] == []
            _verify(backend, query, sketch, cut, length, count)
        backend.save(output / "edited.sc")


def _verify(backend, query, sketch, cut, length, count):
    feature = query(backend, "timeline.inspect", {"feature": cut})
    assert feature["id"] == cut
    assert feature["suppressed"] is (count == 0)
    assert feature["error"] is None
    (body,) = backend.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-40, -length / 2, -2))
    assert body.maximum == pytest.approx((40, length / 2, 2))
    assert body.volume_mm3 == pytest.approx(
        (80 * length - (1 + count) * 4 * math.pi) * 4
    )
    params = query(backend, "parameters.list", {"filter": "user"})
    assert [row["name"] for row in params["parameters"]] == ["length_mm"]
    inspected = query(backend, "sketch.inspect", {"sketch": sketch})
    assert len(inspected["profiles"]) == max(1, count)

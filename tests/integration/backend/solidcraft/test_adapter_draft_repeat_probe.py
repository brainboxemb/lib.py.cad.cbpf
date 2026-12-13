"""Research actual Combine feature replay after a detached Draft tool."""

import math

import pytest

from cbpf.ir import BoxIR, DraftIR, ModelIR, ShapeIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR
from cbpf.shared.geometry import Faces, Plane


@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("initial_count", [1, 3])
def test_draft_combine_replay(initial_count, operation, native_case, native_session, native_query):
    """Given: A closed stock and a separately drafted, consumed tool.
    When: Repeat the exact Combine and mirror the cut row if applicable.
    Then: The stock alone retains the expected sections and editable history.
    """
    output, command = native_case(f"draft_combine_replay_{operation}_{initial_count}")
    design = output / "model.sc"
    cut = operation == "cut"
    stock = ShapeIR(BoxIR(44, 60, 12), position=(0, 0, 6), name="Stock")
    blank = ShapeIR(
        BoxIR(20, 8, 6), position=(12, -15, 7 if cut else 14), name="Tool"
    )
    angle = ParameterIR("draft_deg", LiteralIR(3), "deg")
    tool = ShapeIR(
        DraftIR(
            blank,
            angle,
            (Faces.FRONT, Faces.BACK),
            ConstructionPlaneIR(Plane.YZ, (2, 0, 0)),
            (1, 0, 0),
        ),
        name="Tool",
    )
    combined = ShapeIR(BooleanIR(stock, tool, operation), name="Stock")

    def verify(backend, angle, count, mirrored, pitch=15):
        (body,) = backend.measure()
        assert body.name == "Stock" and body.closed
        factor = math.tan(math.radians(angle))
        delta = 20 * (6 if cut else 5) * (8 - 20 * factor)
        expected = 44 * 60 * 12 + (-1 if cut else 1) * count * delta
        if mirrored:
            expected -= count * delta
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-22, -30, 0), abs=1e-5)
        assert body.maximum == pytest.approx((22, 30, 12 if cut else 17), abs=1e-5)
        samples = [
            (x * row_sign, x, -15 + station * pitch, side)
            for row_sign in ((1, -1) if mirrored else (1,))
            for x in (4, 12, 20)
            for station in range(count)
            for side in (-1, 1)
        ]
        z = 7 if cut else 14
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Stock"],
                "clouds": False,
                "rays": [
                    {
                        "origin": [x, y if cut else y + side * 7, z],
                        "dir": [0, side if cut else -side, 0],
                    }
                    for x, _, y, side in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, original_x, y, side) in zip(hits, samples, strict=True):
            half = 4 - (original_x - 2) * factor
            assert hit["point"] == pytest.approx([x, y + side * half, z], abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((combined,)))
        verify(backend, 3, 1, False)
        (request,) = [
            row["request"]
            for row in backend.trace
            if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
            == "solid.combine"
        ]
        (response,) = [
            row["response"]
            for row in backend.trace
            if row.get("response", {}).get("id") == request["id"]
        ]
        applied = backend._payload(response["result"])
        identity = applied["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert name == applied["name"]
        native_query(
            backend, "parameters.add",
            {"name": "repeat_count", "expression": str(initial_count), "unit": ""},
        )
        native_query(
            backend, "parameters.add",
            {"name": "pitch_mm", "expression": "15 mm", "unit": "mm"},
        )
        repeated = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": "repeat_count",
                "spacing1": "pitch_mm",
                "dir1": [0, 1, 0],
            },
        )
        assert repeated["bodies"] == ["Stock"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend, 3, initial_count, False)
        if cut:
            pattern_name = native_query(
                backend, "timeline.inspect", {"feature": repeated["feature"]}
            )["name"]
            assert pattern_name != name
            reflected = native_query(
                backend, "solid.mirror", {"features": [name, pattern_name], "plane": "YZ"}
            )
            assert reflected["bodies"] == ["Stock"]
            assert reflected["created_bodies"] == reflected["removed_bodies"] == []
            verify(backend, 3, initial_count, True)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 3, initial_count, cut)
        for name, value, angle, count, pitch in (
            ("draft_deg", "-3 deg", -3, initial_count, 15),
            ("repeat_count", 2, -3, 2, 15),
            ("repeat_count", 1, -3, 1, 15),
            ("repeat_count", 3, -3, 3, 15),
            ("pitch_mm", "12 mm", -3, 3, 12),
            ("pitch_mm", "15 mm", -3, 3, 15),
            ("draft_deg", "3 deg", 3, 3, 15),
            ("repeat_count", initial_count, 3, initial_count, 15),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(backend, angle, count, cut, pitch)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, angle, count, cut, pitch)

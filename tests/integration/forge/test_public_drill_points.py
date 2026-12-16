"""Measure public blind drill points across saved Hole-family edits."""

import math

import pytest

from cbpf import (
    Box,
    CounterboreHole,
    CountersinkHole,
    Hole,
    Parameter,
    ThreadedHole,
    feature,
)
from cbpf.ir import ModelIR


@pytest.mark.parametrize("kind", ["simple", "counterbore", "countersink", "threaded"])
@pytest.mark.parametrize("placement", ["absolute", "face"])
@pytest.mark.verifies("VER-DRILL-POINT-REPLAY", id="TEST-DRILL-POINT-REPLAY")
def test_blind_drill_point_replay(
    kind, placement, native_case, native_session, native_query
):
    """Given: A blind hole with independent point angle, depth and bore size.
    When: Edit the saved feature parameters, including a flat 180-degree point.
    Then: Analytic removal, exact target identity and point geometry persist.
    """
    output, command = native_case(f"drill_point_{kind}_{placement}")
    path = output / "model.sc"
    query = native_query
    stock = Box(40, 40, 40, name="Stock")
    witness = Box(2, 2, 2, name="Witness").move(x=100)
    diameter = 5 if kind == "threaded" else 6

    def check(backend, depth, diameter, angle):
        r = diameter / 2
        tip = 0 if angle == 180 else r / math.tan(math.radians(angle / 2))
        removed = math.pi * r**2 * (depth + tip / 3)
        if kind == "counterbore":
            removed += math.pi * (7**2 - r**2) * 3
        elif kind == "countersink":
            recess = 7 - r
            removed += math.pi * recess * (7**2 + 7 * r + r**2) / 3
            removed -= math.pi * r**2 * recess
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Stock", "Witness"}
        body, sentinel = bodies["Stock"], bodies["Witness"]
        assert body.closed and sentinel.closed
        assert body.minimum == pytest.approx((-20, -20, -20))
        assert body.maximum == pytest.approx((20, 20, 20))
        assert body.volume_mm3 == pytest.approx(64000 - removed, abs=1e-4)
        assert sentinel.volume_mm3 == pytest.approx(8)
        shoulder = 20 - depth
        points = [[0, 0, shoulder + 0.1], [0, 0, shoulder - tip - 0.1]]
        classes = ["outside", "inside"]
        if tip:
            points.extend(
                [[0, 0, shoulder - tip / 2], [r * 0.8, 0, shoulder - tip / 2]]
            )
            classes.extend(["outside", "inside"])
        result = query(
            backend,
            "inspect.classify_points",
            {"body": "Stock", "points": points},
        )["results"]
        assert [item["class"] for item in result] == classes
        assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature

    with native_session(output, command, role="build") as backend:
        depth = Parameter("depth_mm", 10)
        angle = Parameter("point_deg", 118)
        bore = Parameter("diameter_mm", diameter)
        if kind == "threaded":
            hole = ThreadedHole(thread="M6", depth=depth, tip_angle_deg=angle)
        elif kind == "counterbore":
            hole = CounterboreHole(
                d=bore,
                depth=depth,
                tip_angle_deg=angle,
                counterbore_d=14,
                counterbore_depth=3,
            )
        elif kind == "countersink":
            hole = CountersinkHole(
                d=bore, depth=depth, tip_angle_deg=angle, countersink_d=14
            )
        else:
            hole = Hole(d=bore, depth=depth, tip_angle_deg=angle)
        placed = hole.on(stock.top) if placement == "face" else hole.at(0, 0, 20)
        model = stock + placed
        executed = backend.execute(ModelIR((witness.to_ir(), model.to_ir())))
        feature = executed.created_features[-1]
        check(backend, 10, diameter, 118)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 10, diameter, 118)
        edits = [("depth_mm", 14), ("point_deg", 135), ("point_deg", 180)]
        if kind != "threaded":
            edits.append(("diameter_mm", 8))
        edits.extend([("point_deg", 118), ("depth_mm", 10)])
        if kind != "threaded":
            edits.append(("diameter_mm", diameter))
        depth, bore, angle = 10, diameter, 118
        for key, value in edits:
            changed = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert changed["errors"] == []
            if key == "depth_mm":
                depth = value
            elif key == "diameter_mm":
                bore = value
            else:
                angle = value
            check(backend, depth, bore, angle)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, depth, bore, angle)


@pytest.mark.verifies("VER-DRILL-POINT-PATTERN", id="TEST-DRILL-POINT-PATTERN")
def test_drill_point_pattern(native_case, native_session, native_query):
    """Given: A face-attached pointed hole and its named linear pattern.
    When: Edit the saved drill angle and reopen.
    Then: Every hole retains its expected cylindrical and conical removal.
    """
    output, command = native_case("drill_point_pattern")
    path = output / "model.sc"
    stock = Box(80, 40, 20, name="Stock")
    point = Parameter("point_deg", 118)
    with feature("drill") as drill:
        drilled = stock + Hole(d=6, depth=8, tip_angle_deg=point).on(
            stock.top, x=-20
        )
    model = drilled.linear_pattern(feature=drill, count=3, spacing=20)

    def check(backend, angle):
        tip = 0 if angle == 180 else 3 / math.tan(math.radians(angle / 2))
        (body,) = backend.measure()
        assert body.name == "Stock" and body.closed
        assert body.volume_mm3 == pytest.approx(
            64000 - 3 * math.pi * 9 * (8 + tip / 3), abs=1e-4
        )
        z = 2 - tip / 2 if tip else 1.9
        points = [[x, 0, z] for x in (-20, 0, 20)]
        observed = native_query(
            backend, "inspect.classify_points", {"body": "Stock", "points": points}
        )["results"]
        expected = "outside" if tip else "inside"
        assert [row["class"] for row in observed] == [expected] * 3

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((model.to_ir(),)))
        check(backend, 118)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        for angle in (118, 135, 180, 118):
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "point_deg", "expression": angle},
            )
            assert changed["errors"] == []
            check(backend, angle)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            check(backend, angle)

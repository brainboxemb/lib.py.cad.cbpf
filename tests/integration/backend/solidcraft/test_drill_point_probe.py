"""Direct drill-point feasibility on pinned SolidCraft; not public acceptance."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("kind", ["simple", "counterbore", "countersink", "threaded"])
def test_blind_drill_point_replay(kind, native_case, native_session, native_query):
    """Given: A blind hole with independent point angle, depth and bore size.
    When: Edit the saved feature parameters, including a flat 180-degree point.
    Then: Analytic removal, exact target identity and point geometry persist.
    """
    output, command = native_case(f"drill_point_{kind}")
    path = output / "model.sc"
    query = native_query
    stock = ShapeIR(BoxIR(40, 40, 40), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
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
        backend.execute(ModelIR((stock, witness)))
        for name, value, unit in (
            ("depth_mm", 10, "mm"),
            ("point_deg", 118, "deg"),
            ("diameter_mm", diameter, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        params = {
            "position": [0, 0, 20],
            "direction": [0, 0, -1],
            "depth": "depth_mm",
            "tip_angle": "point_deg",
            "targets": ["Stock"],
        }
        if kind == "threaded":
            params["thread"] = "M6"
        else:
            params["diameter"] = "diameter_mm"
        if kind == "counterbore":
            params.update(type="counterbore", cb_diameter=14, cb_depth=3)
        elif kind == "countersink":
            params.update(type="countersink", cs_diameter=14, cs_angle=90)
        feature = query(backend, "solid.hole", params)["feature"]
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

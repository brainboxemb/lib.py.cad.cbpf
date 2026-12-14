"""Focused research of CNC selected corner and skip effects."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("mixed", [False, True])
def test_dogbone_selected_corner_subset(
    mixed, native_case, native_session, native_query
):
    """Given: A blind pocket and a selection of two of its four corners.
    When: Apply reliefs, optionally mixing in ineligible edges, and edit.
    Then: Relieve only the selected corners, report skips and retain the floor.
    """
    output, command = native_case(f"dogbone_subset_{mixed}")
    design = output / "model.sc"
    plate = ShapeIR(
        BoxIR(40, 30, 10), position=(20, 15, 0), anchor="bottom", name="Plate"
    )
    witness = ShapeIR(
        BoxIR(2, 2, 2), position=(60, 0, 0), anchor="bottom", name="Sentinel"
    )
    values = {"pocket_width": 20, "bit_diameter": 3}

    def verify(backend):
        width, diameter = (values[key] for key in ("pocket_width", "bit_diameter"))
        radius = diameter / 2
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Plate", "Sentinel"}
        body = bodies["Plate"]
        assert body.closed
        assert body.minimum == pytest.approx((0, 0, 0))
        assert body.maximum == pytest.approx((40, 30, 10))
        removed = width * 14 * 6 + 2 * (math.pi / 2 - 1) * radius**2 * 6
        assert body.volume_mm3 == pytest.approx(12000 - removed, rel=1e-7)
        sentinel = bodies["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((59, -1, 0))
        assert sentinel.maximum == pytest.approx((61, 1, 2))
        points = []
        for x, y, sx, sy, relieved in (
            (10, 8, 1, 1, False),
            (10 + width, 8, -1, 1, True),
            (10 + width, 22, -1, -1, True),
            (10, 22, 1, -1, False),
        ):
            points.append(
                (
                    x + sx * radius / math.sqrt(2),
                    y - sy * radius / 10,
                    4 if relieved else 10,
                )
            )
        reply = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 20], "dir": [0, 0, -1]} for x, y, _ in points
                ],
            },
        )
        assert reply["frame"] == "rays" and not reply.get("warnings")
        assert len(reply["hits"]) == len(points)
        for hit, point in zip(reply["hits"], points, strict=True):
            assert hit["point"] == pytest.approx(point, abs=1e-5)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "SelectedReliefs"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((plate, witness)))
        for key, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "length": "pocket_width",
                "width": 14,
                "height": 7,
                "corner": [10, 8, 4],
                "operation": "cut",
                "targets": ["Plate"],
            },
        )
        edges = [[30, 8, 7], [30, 22, 7]]
        if mixed:
            edges += [[0, 0, 5], [20, 8, 4]]
        reply = native_query(
            backend,
            "solid.dogbone",
            {
                "body": "Plate",
                "edges": edges,
                "diameter": "bit_diameter",
                "along": "Z",
                "name": "SelectedReliefs",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert reply["relieved"] == 2, reply
        assert len(reply["relieved_edges"]) == 2
        assert {item["reason"] for item in reply["skipped"]} == (
            {"convex", "not_along_axis"} if mixed else set()
        ), reply
        assert len(reply["skipped"]) == (2 if mixed else 0)
        assert reply["changed_bodies"] == ["Plate"]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("pocket_width", 24),
            ("bit_diameter", 4.5),
            ("pocket_width", 16),
            ("bit_diameter", 2),
            ("pocket_width", 20),
            ("bit_diameter", 3),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
        native_query(
            backend,
            "solid.box",
            {
                "length": 40,
                "width": 30,
                "height": 4,
                "operation": "intersect",
                "targets": ["Plate"],
            },
        )
        floor = next(body for body in backend.measure() if body.name == "Plate")
        assert floor.closed
        assert floor.volume_mm3 == pytest.approx(4800)
        assert floor.minimum == pytest.approx((0, 0, 0))
        assert floor.maximum == pytest.approx((40, 30, 4))

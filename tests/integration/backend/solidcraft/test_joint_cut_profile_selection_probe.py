"""Measure the difference between default sketch material and all regions."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("all_regions", [False, True])
def test_joint_cut_profile_material_selection(
    all_regions, native_case, native_session, native_query
):
    """Given: Three annular sketches over two selected bodies and a sentinel.
    When: Cut the default material or explicitly select all enclosed regions.
    Then: The exact annular or filled-disc cut area follows saved depth edits.
    """
    output, command = native_case(f"joint_cut_profile_selection_{all_regions}")
    design = output / "model.sc"
    roots = tuple(
        ShapeIR(BoxIR(10, 10, 10), position=(x, 0, 5), name=name)
        for x, name in ((0, "A"), (20, "B"), (40, "Sentinel"))
    )
    feature = feature_name = None
    area = math.pi * (9 if all_regions else 8)

    def verify(backend, depth):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(measured) == len(bodies) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        for x, name in ((0, "A"), (20, "B"), (40, "Sentinel")):
            body = bodies[name]
            expected = 1000 if name == "Sentinel" else 1000 - area * depth
            assert body.closed
            assert body.volume_mm3 == pytest.approx(expected, abs=1e-5)
            assert body.minimum == pytest.approx((x - 5, -5, 0), abs=1e-5)
            assert body.maximum == pytest.approx((x + 5, 5, 10), abs=1e-5)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR(roots))
        native_query(
            backend,
            "parameters.add",
            {"name": "depth_mm", "expression": 2, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Annuli"})
        for x in (0, 20, 40):
            for diameter in (6, 2):
                native_query(
                    backend,
                    "sketch.circle.center",
                    {"center": [x, 0], "diameter": diameter},
                )
        native_query(backend, "sketch.finish", {})
        params = {
            "sketch": "Annuli",
            "distance": "depth_mm",
            "operation": "cut",
            "targets": ["B", "A"],
        }
        if all_regions:
            params["profiles"] = "all"
        cut = native_query(backend, "solid.extrude", params)
        assert set(cut["bodies"]) == {"A", "B", "Sentinel"}
        assert set(cut["changed_bodies"]) == {"A", "B"}
        assert cut["created_bodies"] == cut["removed_bodies"] == []
        feature = cut["feature"]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        verify(backend, 2)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 2)
        for depth in (5, 8, 2):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "depth_mm", "expression": depth},
            )
            assert edit["errors"] == [], edit
            verify(backend, depth)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)

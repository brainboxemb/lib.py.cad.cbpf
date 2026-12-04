"""Probe the native multi-feature pattern contract without frontend changes."""

import math

import pytest

from forge.ir import BoxIR, ModelIR, ShapeIR


def test_native_two_cut_features_saved_pattern(
    native_case, native_session, native_query
):
    """Verify native pattern support before changing the public adapter.

    Given: A plate with a cylindrical bore and adjoining truncated cone cut.
    When: Both observed feature names are patterned and parameters edited.
    Then: The receiving body alone survives, with exact blind bore volumes.
    """
    output, command = native_case("composed_cut_pattern_probe")
    query = native_query
    with native_session(output, command) as backend:
        backend.execute(ModelIR((ShapeIR(BoxIR(100, 10, 40), name="Plate"),)))
        for name, value, unit in (
            ("columns_count", 3, ""),
            ("pitch_mm", 20, "mm"),
            ("straight_mm", 1.5, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        common = {"axis": "Y", "operation": "cut", "targets": ["Plate"]}
        cylinder = query(
            backend,
            "solid.cylinder",
            {
                **common,
                "diameter": 3,
                "height": "straight_mm",
                "base": [-30, -5, -10],
            },
        )
        cone = query(
            backend,
            "solid.cone",
            {
                **common,
                "diameter": 3,
                "top_diameter": 2,
                "height": 0.5,
                "base": [-30, "(-5 mm + straight_mm)", -10],
            },
        )
        names = [
            query(backend, "timeline.inspect", {"feature": result["feature"]})["name"]
            for result in (cylinder, cone)
        ]
        assert len(set(names)) == 2
        _verify(backend, query, 1, 1, 20, 1.5)
        query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": names,
                "count1": "columns_count",
                "spacing1": "pitch_mm",
                "dir1": [1, 0, 0],
                "alignment": "right",
                "reversed": False,
                "count2": 2,
                "spacing2": 20,
                "dir2": [0, 0, 1],
                "alignment2": "right",
                "reversed2": False,
            },
        )
        _verify(backend, query, 3, 2, 20, 1.5)
        backend.save(output / "model.sc")

    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, query, 3, 2, 20, 1.5)
        for count, pitch, straight in ((2, 18, 1), (4, 17, 2), (3, 20, 1.5)):
            for name, value in (
                ("columns_count", count),
                ("pitch_mm", pitch),
                ("straight_mm", straight),
            ):
                change = query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == [], (name, change)
            _verify(backend, query, count, 2, pitch, straight)


def _verify(backend, query, count, rows, pitch, straight):
    (body,) = backend.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-50, -5, -20))
    assert body.maximum == pytest.approx((50, 5, 20))
    cylinder = math.pi * 1.5**2 * straight
    frustum = math.pi * 0.5 * (1.5**2 + 1.5 + 1) / 3
    assert body.volume_mm3 == pytest.approx(40000 - count * rows * (cylinder + frustum))
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    centers = {
        (
            round(face["cylinder"]["origin"][0], 6),
            round(face["cylinder"]["origin"][2], 6),
        )
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(1.5)
    }
    assert centers == {
        (-30 + col * pitch, -10 + row * 20)
        for col in range(count)
        for row in range(rows)
    }

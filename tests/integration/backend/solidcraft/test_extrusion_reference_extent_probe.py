"""Measure reference extrusion modes on the pinned SolidCraft runtime.

Research only: direct command witnesses, not public CBPF acceptance.
"""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


def _parameter(backend, query, name, value):
    query(
        backend,
        "parameters.add",
        {"name": name, "expression": value, "unit": "mm"},
    )


def _plane(backend, query, name, offset):
    query(
        backend,
        "construct.plane.offset",
        {"base": "XY", "offset": offset, "name": name},
    )


def _circle(backend, query):
    identity = query(backend, "sketch.create", {"plane": "XY", "name": "Profile"})[
        "sketch"
    ]
    query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
    query(backend, "sketch.finish", {})
    return identity


def _witness(backend):
    backend.execute(
        ModelIR((ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness"),))
    )


def _edit(backend, query, name, value):
    result = query(backend, "parameters.change", {"name": name, "expression": value})
    assert result["errors"] == []


def _check_extrusion(backend, query, feature, lower, upper):
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"Witness", "Extrusion"}
    witness, extrusion = bodies["Witness"], bodies["Extrusion"]
    assert witness.closed and witness.volume_mm3 == pytest.approx(8)
    assert witness.minimum == pytest.approx((99, -1, -1))
    assert witness.maximum == pytest.approx((101, 1, 1))
    assert extrusion.closed
    assert extrusion.minimum == pytest.approx((-5, -5, lower))
    assert extrusion.maximum == pytest.approx((5, 5, upper))
    assert extrusion.volume_mm3 == pytest.approx(math.pi * 25 * (upper - lower))
    inspected = query(backend, "timeline.inspect", {"feature": feature})
    assert inspected["id"] == feature and inspected["name"] == "Extrusion"


@pytest.mark.parametrize("direction", ["positive", "negative"])
def test_to_object_plane_and_offset(
    direction, native_case, native_session, native_query
):
    """Given: A named plane and an independent editable offset.
    When: Change both parameters and reopen the saved extrusion.
    Then: The exact end bounds and original feature identity follow both.
    """
    output, command = native_case(f"to_object_plane_{direction}")
    path = output / "model.sc"
    query = native_query
    sign = 1 if direction == "positive" else -1

    def check(backend, reach, offset):
        end = sign * (reach + offset)
        _check_extrusion(backend, query, feature, min(0, end), max(0, end))

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "reach_mm", 20)
        _parameter(backend, query, "extra_mm", 3)
        _plane(backend, query, "Stop", "reach_mm" if sign == 1 else "-reach_mm")
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "to": {"plane": "Stop"},
                "to_offset": "extra_mm",
                "direction": direction,
                "operation": "new",
                "name": "Extrusion",
                "body_name": "Extrusion",
            },
        )["feature"]
        check(backend, 20, 3)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 3)
        for key, value, reach, offset in (
            ("reach_mm", 30, 30, 3),
            ("extra_mm", -2, 30, -2),
            ("reach_mm", 20, 20, -2),
            ("extra_mm", 3, 20, 3),
        ):
            _edit(backend, query, key, value)
            check(backend, reach, offset)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, reach, offset)


@pytest.mark.parametrize("two_objects", [False, True])
def test_second_reference_extent(
    two_objects, native_case, native_session, native_query
):
    """Given: Independent primary and second-side extent definitions.
    When: Edit their lengths, reference planes and offset and reopen.
    Then: Each side follows its own inputs with the original feature identity.
    """
    output, command = native_case(f"second_reference_{two_objects}")
    path = output / "model.sc"
    query = native_query

    def check(backend, up, down, extra):
        _check_extrusion(backend, query, feature, -(down + extra), up)

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "up_mm", 10)
        _parameter(backend, query, "down_mm", 20)
        _parameter(backend, query, "extra_mm", 2)
        _plane(backend, query, "Lower", "-down_mm")
        if two_objects:
            _plane(backend, query, "Upper", "up_mm")
        sketch = _circle(backend, query)
        primary = {"to": {"plane": "Upper"}} if two_objects else {"distance": "up_mm"}
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                **primary,
                "to2": {"plane": "Lower"},
                "to_offset2": "extra_mm",
                "direction": "positive",
                "operation": "new",
                "name": "Extrusion",
                "body_name": "Extrusion",
            },
        )["feature"]
        check(backend, 10, 20, 2)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 10, 20, 2)
        for key, value, up, down, extra in (
            ("up_mm", 15, 15, 20, 2),
            ("down_mm", 25, 15, 25, 2),
            ("extra_mm", -3, 15, 25, -3),
        ):
            _edit(backend, query, key, value)
            check(backend, up, down, extra)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, up, down, extra)


@pytest.mark.parametrize("from_object", [False, True])
def test_start_reference_or_offset(
    from_object, native_case, native_session, native_query
):
    """Given: An offset start and optionally a named start plane.
    When: Edit the offset, length and optional plane and reopen.
    Then: The same solid follows the independently authored start and length.
    """
    output, command = native_case(f"start_extent_{from_object}")
    path = output / "model.sc"
    query = native_query
    base = 20 if from_object else 0
    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "offset_mm", 3)
        _parameter(backend, query, "depth_mm", 10)
        if from_object:
            _parameter(backend, query, "start_mm", base)
            _plane(backend, query, "Start", "start_mm")
        sketch = _circle(backend, query)
        params = {
            "sketch": sketch,
            "distance": "depth_mm",
            "start_offset": "offset_mm",
            "direction": "positive",
            "operation": "new",
            "name": "Extrusion",
            "body_name": "Extrusion",
        }
        if from_object:
            params["from"] = {"plane": "Start"}
        feature = query(backend, "solid.extrude", params)["feature"]
        _check_extrusion(backend, query, feature, base + 3, base + 13)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        _check_extrusion(backend, query, feature, base + 3, base + 13)
        _edit(backend, query, "offset_mm", 5)
        _check_extrusion(backend, query, feature, base + 5, base + 15)
        _edit(backend, query, "depth_mm", 17)
        if from_object:
            _edit(backend, query, "start_mm", 30)
            base = 30
        _check_extrusion(backend, query, feature, base + 5, base + 22)
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        _check_extrusion(backend, query, feature, base + 5, base + 22)


def test_to_next_tracks_nearest_body(native_case, native_session, native_query):
    """Given: A new extrusion towards an earlier body.
    When: Move the stopping body by a parameter edit and reopen.
    Then: The exact extrusion bounds follow its lower face without consuming it.
    """
    output, command = native_case("to_next_tracks_body")
    path = output / "model.sc"
    query = native_query

    def check(backend, height):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Slab", "Extrusion"}
        slab, extrusion = bodies["Slab"], bodies["Extrusion"]
        assert slab.closed and slab.volume_mm3 == pytest.approx(800)
        assert slab.minimum == pytest.approx((-10, -10, height))
        assert slab.maximum == pytest.approx((10, 10, height + 2))
        assert extrusion.closed
        assert extrusion.minimum == pytest.approx((-5, -5, 0))
        assert extrusion.maximum == pytest.approx((5, 5, height))
        assert extrusion.volume_mm3 == pytest.approx(25 * math.pi * height)
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Extrusion"

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "height_mm", 20)
        query(
            backend,
            "solid.box",
            {
                "length": 20,
                "width": 20,
                "height": 2,
                "corner": [-10, -10, "height_mm"],
                "body_name": "Slab",
            },
        )
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "to_next": True,
                "operation": "new",
                "name": "Extrusion",
                "body_name": "Extrusion",
            },
        )["feature"]
        check(backend, 20)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20)
        for height in (35, 25, 20):
            _edit(backend, query, "height_mm", height)
            check(backend, height)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height)

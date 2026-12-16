"""Measure reference extrusion modes on the pinned SolidCraft runtime.

Research only: direct command witnesses, not public CBPF acceptance.
"""

import json
import math
from zipfile import ZipFile, is_zipfile

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError


def _parameter(backend, query, name, value):
    query(
        backend,
        "parameters.add",
        {"name": name, "expression": value, "unit": "mm"},
    )


def _plane(backend, query, name, offset):
    return query(
        backend,
        "construct.plane.offset",
        {"base": "XY", "offset": offset, "name": name},
    )["feature"]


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
@pytest.mark.parametrize("use_id", [False, True])
def test_to_object_plane_and_offset(
    direction, use_id, native_case, native_session, native_query
):
    """Given: A named plane and an independent editable offset.
    When: Change both parameters and reopen the saved extrusion.
    Then: The exact end bounds and original feature identity follow both.
    """
    output, command = native_case(f"to_object_plane_{direction}_{use_id}")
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
        stop = _plane(backend, query, "Stop", "reach_mm" if sign == 1 else "-reach_mm")
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "to": {"plane": stop if use_id else "Stop"},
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
@pytest.mark.parametrize("use_id", [False, True])
def test_second_reference_extent(
    two_objects, use_id, native_case, native_session, native_query
):
    """Given: Independent primary and second-side extent definitions.
    When: Edit their lengths, reference planes and offset and reopen.
    Then: Each side follows its own inputs with the original feature identity.
    """
    output, command = native_case(f"second_reference_{two_objects}_{use_id}")
    path = output / "model.sc"
    query = native_query

    def check(backend, up, down, extra):
        _check_extrusion(backend, query, feature, -(down + extra), up)

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "up_mm", 10)
        _parameter(backend, query, "down_mm", 20)
        _parameter(backend, query, "extra_mm", 2)
        lower = _plane(backend, query, "Lower", "-down_mm")
        primary = {"distance": "up_mm"}
        if two_objects:
            upper = _plane(backend, query, "Upper", "up_mm")
            primary = {"to": {"plane": upper if use_id else "Upper"}}
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                **primary,
                "to2": {"plane": lower if use_id else "Lower"},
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


@pytest.mark.parametrize("start_reference", [None, "name", "id"])
@pytest.mark.parametrize("direction", ["positive", "negative", "symmetric"])
def test_start_reference_or_offset(
    start_reference, direction, native_case, native_session, native_query
):
    """Given: An offset start and optionally a named start plane.
    When: Edit the offset, length and optional plane and reopen.
    Then: The same solid follows the independently authored start and length.
    """
    output, command = native_case(f"start_extent_{start_reference}_{direction}")
    path = output / "model.sc"
    query = native_query
    base = 20 if start_reference else 0

    def check(backend, offset, depth):
        center = base + offset
        lower, upper = {
            "positive": (center, center + depth),
            "negative": (center - depth, center),
            "symmetric": (center - depth / 2, center + depth / 2),
        }[direction]
        _check_extrusion(backend, query, feature, lower, upper)

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "offset_mm", 3)
        _parameter(backend, query, "depth_mm", 10)
        if start_reference:
            _parameter(backend, query, "start_mm", base)
            start = _plane(backend, query, "Start", "start_mm")
        sketch = _circle(backend, query)
        params = {
            "sketch": sketch,
            "distance": "depth_mm",
            "start_offset": "offset_mm",
            "direction": direction,
            "operation": "new",
            "name": "Extrusion",
            "body_name": "Extrusion",
        }
        if start_reference:
            params["from"] = {"plane": start if start_reference == "id" else "Start"}
        feature = query(backend, "solid.extrude", params)["feature"]
        check(backend, 3, 10)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 3, 10)
        _edit(backend, query, "offset_mm", 5)
        check(backend, 5, 10)
        _edit(backend, query, "depth_mm", 17)
        if start_reference:
            _edit(backend, query, "start_mm", 30)
            base = 30
        check(backend, 5, 17)
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 5, 17)
        _edit(backend, query, "offset_mm", -4)
        check(backend, -4, 17)
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        check(backend, -4, 17)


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


@pytest.mark.parametrize(
    "mode",
    [
        "positive",
        "negative",
        "both",
        "to_next",
        "all_reference",
        "reference_all",
        "both_reference",
    ],
)
def test_explicit_target_extent(mode, native_case, native_session, native_query):
    """Given: A sketch inside a stock with unrelated bodies along its axis.
    When: Apply a one/two-sided through-all or To Next cut to the stock.
    Then: The stock follows the extent while unrelated bodies remain intact.
    """
    output, command = native_case(f"target_extent_{mode}")
    path = output / "model.sc"
    query = native_query

    def check(backend, height, finite):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Stock", "Above", "Below"}
        stock = bodies["Stock"]
        assert stock.closed
        assert stock.minimum == pytest.approx((-20, -20, -height / 2))
        assert stock.maximum == pytest.approx((20, 20, height / 2))
        depth = {
            "positive": height / 2 - 10 + finite,
            "negative": height / 2 + 10 + finite,
            "both": height,
            "to_next": height / 2 - 10,
            "all_reference": height / 2 - 10 + finite,
            "reference_all": height / 2 + 10 + finite,
            "both_reference": 2 * finite,
        }[mode]
        assert stock.volume_mm3 == pytest.approx(1600 * height - math.pi * 25 * depth)
        for name, z in (("Above", 100), ("Below", -100)):
            witness = bodies[name]
            assert witness.closed and witness.volume_mm3 == pytest.approx(800)
            assert witness.minimum == pytest.approx((-10, -10, z - 1))
            assert witness.maximum == pytest.approx((10, 10, z + 1))
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Bore"

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "stock_mm", 40)
        _parameter(backend, query, "finite_mm", 5)
        query(
            backend,
            "solid.box",
            {
                "length": 40,
                "width": 40,
                "height": "stock_mm",
                "corner": [-20, -20, "-stock_mm / 2"],
                "body_name": "Stock",
            },
        )
        for name, z in (("Above", 99), ("Below", -101)):
            query(
                backend,
                "solid.box",
                {
                    "length": 20,
                    "width": 20,
                    "height": 2,
                    "corner": [-10, -10, z],
                    "body_name": name,
                },
            )
        plane = _plane(backend, query, "Inside", 10)
        sketch = query(
            backend, "sketch.create", {"plane": plane, "name": "BoreProfile"}
        )["sketch"]
        query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
        query(backend, "sketch.finish", {})
        lower = (
            _plane(backend, query, "LowerLimit", "10 mm - finite_mm")
            if mode in ("all_reference", "both_reference")
            else None
        )
        upper = (
            _plane(backend, query, "UpperLimit", "10 mm + finite_mm")
            if mode in ("reference_all", "both_reference")
            else None
        )
        extent = {
            "positive": {"through_all": True, "distance2": "finite_mm"},
            "negative": {"distance": "finite_mm", "through_all2": True},
            "both": {"through_all": True, "through_all2": True},
            "to_next": {"to_next": True},
            "all_reference": {"through_all": True, "to2": {"plane": lower}},
            "reference_all": {"to": {"plane": upper}, "through_all2": True},
            "both_reference": {"to": {"plane": upper}, "to2": {"plane": lower}},
        }[mode]
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                **extent,
                "direction": "positive",
                "operation": "cut",
                "targets": ["Stock"],
                "name": "Bore",
            },
        )["feature"]
        check(backend, 40, 5)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 40, 5)
        _edit(backend, query, "stock_mm", 50)
        check(backend, 50, 5)
        if mode in ("positive", "negative"):
            _edit(backend, query, "finite_mm", 8)
            check(backend, 50, 8)
            _edit(backend, query, "finite_mm", 0)
            check(backend, 50, 0)
        elif mode in ("all_reference", "reference_all", "both_reference"):
            _edit(backend, query, "finite_mm", 8)
            check(backend, 50, 8)
            _edit(backend, query, "finite_mm", 3)
            check(backend, 50, 3)
        else:
            _edit(backend, query, "stock_mm", 40)
            check(backend, 40, 5)
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        if mode in ("positive", "negative"):
            check(backend, 50, 0)
        elif mode in ("all_reference", "reference_all", "both_reference"):
            check(backend, 50, 3)
        else:
            check(backend, 40, 5)


@pytest.mark.parametrize("mode", ["positive", "negative", "second", "from"])
def test_face_pick_extent(mode, native_case, native_session, native_query):
    """Given: A moving slab with one exact planar face as the selected limit.
    When: Use its observed pick point, change the slab parameter and reopen.
    Then: The saved face identity and independent solid bounds follow that face.
    """
    output, command = native_case(f"face_extent_{mode}")
    path = output / "model.sc"
    query = native_query
    sign = 1 if mode == "positive" else -1
    field = "from" if mode == "from" else "to2" if mode == "second" else "to"

    def check(backend, height):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Stop", "Extrusion"}
        stop = bodies["Stop"]
        assert stop.closed and stop.volume_mm3 == pytest.approx(800)
        z = height if sign > 0 else -height - 2
        assert stop.minimum == pytest.approx((-10, -10, z))
        assert stop.maximum == pytest.approx((10, 10, z + 2))
        lower, upper = {
            "positive": (0, height),
            "negative": (-height, 0),
            "second": (-height, 10),
            "from": (-height, -height + 10),
        }[mode]
        extrusion = bodies["Extrusion"]
        assert extrusion.closed
        assert extrusion.minimum == pytest.approx((-5, -5, lower))
        assert extrusion.maximum == pytest.approx((5, 5, upper))
        assert extrusion.volume_mm3 == pytest.approx(math.pi * 25 * (upper - lower))
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Extrusion"
        # timeline.inspect deliberately omits face_names; inspect the saved
        # feature rather than mistaking its point coordinate for a GeoRef.
        backend.save(path)
        if is_zipfile(path):
            with ZipFile(path) as archive:
                document = json.loads(archive.read("document.json"))
        else:
            document = json.loads(path.read_text())
        (saved,) = [item for item in document["features"] if item["id"] == feature]
        assert saved["face_names"] == [face_name], saved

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
                "corner": [-10, -10, "height_mm" if sign > 0 else "-height_mm - 2 mm"],
                "body_name": "Stop",
            },
        )
        faces = query(backend, "model.faces", {"body": "Stop"})["faces"]
        (face,) = [f for f in faces if f.get("plane_normal") == [0, 0, -sign]]
        assert face["exact"] and face["name"]
        face_name = face["name"]
        selected = query(
            backend,
            "inspect.classify_points",
            {"body": "Stop", "points": [face["point"]]},
        )["results"][0]
        assert selected["class"] == "on"
        assert selected["face"] == face_name
        other = query(
            backend,
            "inspect.classify_points",
            {"body": "Witness", "points": [face["point"]]},
        )["results"][0]
        assert other["class"] == "outside"
        sketch = _circle(backend, query)
        params = {
            "sketch": sketch,
            field: face["point"],
            "direction": "negative" if mode == "negative" else "positive",
            "operation": "new",
            "name": "Extrusion",
            "body_name": "Extrusion",
        }
        if mode in ("second", "from"):
            params["distance"] = 10
        feature = query(backend, "solid.extrude", params)["feature"]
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


def test_to_next_switches_nearest_body(native_case, native_session, native_query):
    """Given: Two independent slabs ahead of a new extrusion.
    When: Move the nearest slab beyond the farther slab, then back.
    Then: To Next stops at the current nearest face without consuming either.
    """
    output, command = native_case("to_next_switch_nearest")
    path = output / "model.sc"
    query = native_query

    def check(backend, near, expected):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Near", "Far", "Extrusion"}
        for name, height in (("Near", near), ("Far", 40)):
            slab = bodies[name]
            assert slab.closed and slab.volume_mm3 == pytest.approx(800)
            assert slab.minimum == pytest.approx((-10, -10, height))
            assert slab.maximum == pytest.approx((10, 10, height + 2))
        extrusion = bodies["Extrusion"]
        assert extrusion.closed
        assert extrusion.minimum == pytest.approx((-5, -5, 0))
        assert extrusion.maximum == pytest.approx((5, 5, expected))
        assert extrusion.volume_mm3 == pytest.approx(25 * math.pi * expected)
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Extrusion"

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "near_mm", 20)
        for name, height in (("Near", "near_mm"), ("Far", 40)):
            query(
                backend,
                "solid.box",
                {
                    "length": 20,
                    "width": 20,
                    "height": 2,
                    "corner": [-10, -10, height],
                    "body_name": name,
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
        check(backend, 20, 20)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 20)
        for near, expected in ((50, 40), (10, 10), (20, 20)):
            _edit(backend, query, "near_mm", near)
            check(backend, near, expected)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, near, expected)


@pytest.mark.parametrize("mode", ["first", "second", "both", "to_next"])
def test_attached_face_extent(mode, native_case, native_session, native_query):
    """Given: A profile attached to the exact top face of its receiver.
    When: Cut using each bounded unbounded-side mode and edit the stock.
    Then: The complete receiver depth is removed, with unrelated stock intact.
    """
    output, command = native_case(f"attached_extent_{mode}")
    path = output / "model.sc"
    query = native_query

    def check(backend, height):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Stock", "Above", "Below"}
        stock = bodies["Stock"]
        assert stock.closed
        assert stock.minimum == pytest.approx((-20, -20, 0))
        assert stock.maximum == pytest.approx((20, 20, height))
        assert stock.volume_mm3 == pytest.approx((1600 - 25 * math.pi) * height)
        for name, bottom in (("Above", 100), ("Below", -102)):
            body = bodies[name]
            assert body.closed and body.volume_mm3 == pytest.approx(800)
            assert body.minimum == pytest.approx((-10, -10, bottom))
            assert body.maximum == pytest.approx((10, 10, bottom + 2))
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Bore"

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "stock_mm", 40)
        _parameter(backend, query, "outward_mm", 5)
        query(
            backend,
            "solid.box",
            {
                "length": 40,
                "width": 40,
                "height": "stock_mm",
                "corner": [-20, -20, 0],
                "body_name": "Stock",
            },
        )
        for name, z in (("Above", 100), ("Below", -102)):
            query(
                backend,
                "solid.box",
                {
                    "length": 20,
                    "width": 20,
                    "height": 2,
                    "corner": [-10, -10, z],
                    "body_name": name,
                },
            )
        faces = query(backend, "model.faces", {"body": "Stock"})["faces"]
        (face,) = [item for item in faces if item.get("plane_normal") == [0, 0, 1]]
        assert face["exact"] and face["name"]
        attached = query(
            backend,
            "sketch.create",
            {
                "plane": {
                    "face": face["point"],
                    "body": "Stock",
                    "index": face["index"],
                },
                "name": "BoreProfile",
                "project_edges": False,
            },
        )
        assert attached["attachment"] == "exact_face", attached
        sketch = attached["sketch"]
        query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
        query(backend, "sketch.finish", {})
        extent = {
            "first": {
                "direction": "negative",
                "through_all": True,
                "distance2": "outward_mm",
            },
            "second": {
                "direction": "positive",
                "distance": "outward_mm",
                "through_all2": True,
            },
            "both": {
                "direction": "negative",
                "through_all": True,
                "through_all2": True,
            },
            "to_next": {"direction": "negative", "to_next": True},
        }[mode]
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                **extent,
                "operation": "cut",
                "targets": ["Stock"],
                "name": "Bore",
            },
        )["feature"]
        check(backend, 40)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 40)
        for height in (50, 30, 40):
            _edit(backend, query, "stock_mm", height)
            check(backend, height)
            if mode in ("first", "second"):
                _edit(backend, query, "outward_mm", height / 10)
                check(backend, height)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height)


def test_face_pick_ambiguity_is_observable(native_case, native_session, native_query):
    """Given: Two bodies sharing a planar face at one picked point.
    When: Classify that point against both exact bodies independently.
    Then: Both persistent face names are found; a raw point is not unique.
    """
    output, command = native_case("ambiguous_face_pick")
    query = native_query
    with native_session(output, command, role="build") as backend:
        _witness(backend)
        for name, z in (("Lower", 20), ("Upper", 22)):
            query(
                backend,
                "solid.box",
                {
                    "length": 20,
                    "width": 20,
                    "height": 2,
                    "corner": [-10, -10, z],
                    "body_name": name,
                },
            )
        faces = query(backend, "model.faces", {"body": "Lower"})["faces"]
        (face,) = [item for item in faces if item.get("plane_normal") == [0, 0, 1]]
        assert face["exact"] and face["name"]
        point = face["point"]
        expected_names = []
        for body, normal in (("Lower", [0, 0, 1]), ("Upper", [0, 0, -1])):
            observed = query(backend, "model.faces", {"body": body})["faces"]
            (boundary,) = [
                item for item in observed if item.get("plane_normal") == normal
            ]
            assert boundary["exact"] and boundary["name"]
            classified = query(
                backend,
                "inspect.classify_points",
                {"body": body, "points": [point]},
            )["results"][0]
            assert classified["class"] == "on"
            assert classified["face"] == boundary["name"]
            assert classified["normal"] == pytest.approx(normal)
            expected_names.append(boundary["name"])
        assert len(set(expected_names)) == 2


@pytest.mark.parametrize("conflict", [None, "symmetric", "through_all"])
def test_to_next_invalid_is_atomic(conflict, native_case, native_session, native_query):
    """Given: A closed profile and an unrelated body beyond its lateral reach.
    When: Request To Next without a hit or with a conflicting extent mode.
    Then: The command refuses without introducing material or timeline entries.
    """
    output, command = native_case(f"to_next_invalid_{conflict}")
    query = native_query
    with native_session(output, command, role="build") as backend:
        _witness(backend)
        sketch = _circle(backend, query)
        before = query(
            backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
        )
        params = {
            "sketch": sketch,
            "to_next": True,
            "operation": "new",
            "name": "InvalidExtent",
            "body_name": "InvalidExtent",
        }
        if conflict == "symmetric":
            params["direction"] = "symmetric"
        elif conflict == "through_all":
            params["through_all"] = True
        diagnostic = "meets no body" if conflict is None else "does not go with"
        with pytest.raises(ForgeError, match=diagnostic):
            query(backend, "solid.extrude", params)
        after = query(
            backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
        )
        assert after["timeline"] == before["timeline"]
        assert after["bodies"] == before["bodies"]
        assert after["params"] == before["params"]
        (witness,) = backend.measure()
        assert witness.name == "Witness"
        assert witness.closed and witness.volume_mm3 == pytest.approx(8)


@pytest.mark.parametrize("reference", ["plane", "face"])
def test_reference_join_participant_boundary(
    reference, native_case, native_session, native_query
):
    """Given: A base, an attached circle and an independent stopping slab.
    When: Join the base to the same level by plane or by selected face.
    Then: The explicit Base target leaves the stopping slab independent.
    """
    output, command = native_case(f"reference_join_{reference}")
    path = output / "model.sc"
    query = native_query

    def check(backend, height):
        bodies = {body.name: body for body in backend.measure()}
        # Run 49779976265 falsified the predicted implicit face-target join:
        # Base, Lid and Witness remained separate even for a face reference.
        # Test that observed participant contract with full geometry and replay.
        assert set(bodies) == {"Witness", "Base", "Lid"}
        base = bodies["Base"]
        assert base.closed
        assert base.volume_mm3 == pytest.approx(16000 + 25 * math.pi * (height - 10))
        assert base.minimum == pytest.approx((-20, -20, 0))
        assert base.maximum == pytest.approx((20, 20, height))
        lid = bodies["Lid"]
        assert lid.closed and lid.volume_mm3 == pytest.approx(800)
        assert lid.minimum == pytest.approx((-10, -10, height))
        assert lid.maximum == pytest.approx((10, 10, height + 2))
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Boss"
        if reference == "face":
            backend.save(path)
            if is_zipfile(path):
                with ZipFile(path) as archive:
                    document = json.loads(archive.read("document.json"))
            else:
                document = json.loads(path.read_text())
            (saved,) = [item for item in document["features"] if item["id"] == feature]
            assert saved["face_names"] == [face_name], saved

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "reach_mm", 30)
        for name, length, height, corner in (
            ("Base", 40, 10, [-20, -20, 0]),
            ("Lid", 20, 2, [-10, -10, "reach_mm"]),
        ):
            query(
                backend,
                "solid.box",
                {
                    "length": length,
                    "width": length,
                    "height": height,
                    "corner": corner,
                    "body_name": name,
                },
            )
        faces = query(backend, "model.faces", {"body": "Base"})["faces"]
        (top,) = [item for item in faces if item.get("plane_normal") == [0, 0, 1]]
        sketch = query(
            backend,
            "sketch.create",
            {
                "plane": {
                    "face": top["point"],
                    "body": "Base",
                    "index": top["index"],
                },
                "name": "BossProfile",
                "project_edges": False,
            },
        )["sketch"]
        query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
        query(backend, "sketch.finish", {})
        if reference == "plane":
            target = {"plane": _plane(backend, query, "Limit", "reach_mm")}
        else:
            faces = query(backend, "model.faces", {"body": "Lid"})["faces"]
            (face,) = [item for item in faces if item.get("plane_normal") == [0, 0, -1]]
            assert face["exact"] and face["name"]
            face_name = face["name"]
            target = face["point"]
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "to": target,
                "direction": "positive",
                "operation": "join",
                "targets": ["Base"],
                "name": "Boss",
            },
        )["feature"]
        check(backend, 30)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 30)
        for height in (35, 25, 30):
            _edit(backend, query, "reach_mm", height)
            check(backend, height)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height)


@pytest.mark.parametrize("direction", ["positive", "negative"])
def test_symbolic_primary_zero(direction, native_case, native_session, native_query):
    """Given: A zero-initial first extent and a nonzero opposite expression.
    When: Independently edit both sides, including another zero-side state.
    Then: The authored fields, bounds and feature remain valid after reopening.
    """
    output, command = native_case(f"symbolic_primary_zero_{direction}")
    path = output / "model.sc"
    query = native_query
    sign = 1 if direction == "positive" else -1

    def check(backend, first, second):
        a, b = sign * first, -sign * second
        _check_extrusion(backend, query, feature, min(a, b), max(a, b))
        row = query(backend, "timeline.inspect", {"feature": feature})
        expressions = {entry["expression"] for entry in row["inputs"]}
        assert {"first_mm", "second_mm"} <= expressions

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "first_mm", 0)
        _parameter(backend, query, "second_mm", 4)
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": "first_mm",
                "distance2": "second_mm",
                "direction": direction,
                "operation": "new",
                "name": "Extrusion",
                "body_name": "Extrusion",
            },
        )["feature"]
        check(backend, 0, 4)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 0, 4)
        for key, value, first, second in (
            ("first_mm", 10, 10, 4),
            ("second_mm", 0, 10, 0),
            ("first_mm", 17, 17, 0),
            ("second_mm", 4, 17, 4),
            ("first_mm", 0, 0, 4),
        ):
            _edit(backend, query, key, value)
            check(backend, first, second)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, first, second)


@pytest.mark.parametrize("direction", ["positive", "negative"])
def test_signed_finite_end_crossing(
    direction, native_case, native_session, native_query
):
    """Given: Two finite parameterized sides spanning the sketch.
    When: One entered distance changes sign while the other stays nonzero.
    Then: The solid spans the two actual endpoints, with the original identity.
    """
    output, command = native_case(f"signed_end_crossing_{direction}")
    path = output / "model.sc"
    query = native_query
    sign = 1 if direction == "positive" else -1

    def check(backend, first, second):
        a, b = sign * first, -sign * second
        _check_extrusion(backend, query, feature, min(a, b), max(a, b))

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "first_mm", 10)
        _parameter(backend, query, "second_mm", 4)
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": "first_mm",
                "distance2": "second_mm",
                "direction": direction,
                "operation": "new",
                "name": "Extrusion",
                "body_name": "Extrusion",
            },
        )["feature"]
        check(backend, 10, 4)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 10, 4)
        for key, value, first, second in (
            ("first_mm", -8, -8, 4),
            ("first_mm", 10, 10, 4),
            ("second_mm", -6, 10, -6),
            ("second_mm", 4, 10, 4),
        ):
            _edit(backend, query, key, value)
            check(backend, first, second)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, first, second)


@pytest.mark.parametrize("direction", ["positive", "negative"])
@pytest.mark.parametrize("initial_finite", [0, 5])
def test_primary_reference_and_finite_side(
    direction, initial_finite, native_case, native_session, native_query
):
    """Given: A primary moving reference plane and a finite opposite side.
    When: Edit both independent values, including an initially zero finite side.
    Then: The original extrusion follows both values in either orientation.
    """
    output, command = native_case(f"primary_reference_{direction}_{initial_finite}")
    path = output / "model.sc"
    query = native_query
    sign = 1 if direction == "positive" else -1

    def check(backend, reach, finite):
        a, b = sign * reach, -sign * finite
        _check_extrusion(backend, query, feature, min(a, b), max(a, b))

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "reach_mm", 20)
        _parameter(backend, query, "finite_mm", initial_finite)
        stop = _plane(backend, query, "Limit", "reach_mm" if sign == 1 else "-reach_mm")
        sketch = _circle(backend, query)
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "to": {"plane": stop},
                "distance2": "finite_mm",
                "direction": direction,
                "operation": "new",
                "name": "Extrusion",
                "body_name": "Extrusion",
            },
        )["feature"]
        check(backend, 20, initial_finite)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, initial_finite)
        for key, value, reach, finite in (
            ("reach_mm", 30, 30, initial_finite),
            ("finite_mm", 8, 30, 8),
            ("reach_mm", 20, 20, 8),
            ("finite_mm", initial_finite, 20, initial_finite),
        ):
            _edit(backend, query, key, value)
            check(backend, reach, finite)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, reach, finite)


@pytest.mark.parametrize("direction", ["positive", "negative"])
def test_second_through_all_zero_first(
    direction, native_case, native_session, native_query
):
    """Given: A stock and zero-initial finite primary with second Through All.
    When: The primary changes from zero to a positive length and back.
    Then: Measured material exposes the zero-primary directional boundary.
    """
    output, command = native_case(f"second_all_zero_first_{direction}")
    path = output / "model.sc"
    query = native_query

    def check(backend, first):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Witness", "Stock"}
        stock = bodies["Stock"]
        assert stock.closed
        assert stock.minimum == pytest.approx((-20, -20, -20))
        assert stock.maximum == pytest.approx((20, 20, 20))
        # Pinned extent_sides chooses the opposite reach by first < 0.
        # Both zero-primary directions therefore use the negative reach.
        depth = 10 + first if direction == "negative" and first > 0 else 30 + first
        assert stock.volume_mm3 == pytest.approx(64000 - math.pi * 25 * depth)
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        row = query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Bore"

    with native_session(output, command, role="build") as backend:
        _witness(backend)
        _parameter(backend, query, "first_mm", 0)
        query(
            backend,
            "solid.box",
            {
                "length": 40,
                "width": 40,
                "height": 40,
                "corner": [-20, -20, -20],
                "body_name": "Stock",
            },
        )
        plane = _plane(backend, query, "Inside", 10)
        sketch = query(
            backend, "sketch.create", {"plane": plane, "name": "BoreProfile"}
        )["sketch"]
        query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
        query(backend, "sketch.finish", {})
        feature = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": "first_mm",
                "through_all2": True,
                "direction": direction,
                "operation": "cut",
                "targets": ["Stock"],
                "name": "Bore",
            },
        )["feature"]
        check(backend, 0)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 0)
        for first in (5, 8, 0):
            _edit(backend, query, "first_mm", first)
            check(backend, first)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, first)

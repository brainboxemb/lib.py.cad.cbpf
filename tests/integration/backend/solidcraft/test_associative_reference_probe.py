"""Measure selected associative construction references on pinned SolidCraft.

Research only: direct command witnesses, not public CBPF acceptance.
"""

import math

import pytest

from cbpf.shared.diagnostics import ForgeError


def _feature(backend, query, command, **params):
    return query(backend, command, params)["feature"]


def _definition(backend, query, feature, name):
    row = query(backend, "timeline.inspect", {"feature": feature})
    assert row["id"] == feature and row["name"] == name
    return row["definition"]


def _parameter(backend, query, name, value):
    query(
        backend,
        "parameters.add",
        {"name": name, "expression": value, "unit": "mm"},
    )


def _edit(backend, query, name, value):
    change = query(backend, "parameters.change", {"name": name, "expression": value})
    assert change["errors"] == []


def _plane(backend, query, name, offset, base="XY"):
    return _feature(
        backend, query, "construct.plane.offset", base=base, offset=offset, name=name
    )


def _circle_body(backend, query, plane):
    sketch = query(backend, "sketch.create", {"plane": plane, "name": "Profile"})[
        "sketch"
    ]
    query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
    query(backend, "sketch.finish", {})
    feature = _feature(
        backend,
        query,
        "solid.extrude",
        sketch=sketch,
        distance=4,
        direction="positive",
        operation="new",
        name="Extrusion",
        body_name="Extrusion",
    )
    return sketch, feature


def _refs(value):
    if isinstance(value, dict):
        if "feature" in value and isinstance(value["feature"], int):
            yield value["feature"]
        for item in value.values():
            yield from _refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from _refs(item)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y * w - z * v, z * u - x * w, x * v - y * u)


def _check_consumer(backend, query, sketch, feature, normal, points):
    row = query(backend, "sketch.inspect", {"sketch": sketch})
    frame = row["plane"]
    origin = frame["origin"]
    observed_normal = _cross(frame["x_dir"], frame["y_dir"])
    assert abs(_dot(observed_normal, normal)) == pytest.approx(1, abs=1e-6)
    for point in points:
        assert _dot(origin, normal) == pytest.approx(_dot(point, normal), abs=1e-6)
    bodies = {body.name: body for body in backend.measure()}
    body = bodies["Extrusion"]
    assert body.closed and body.volume_mm3 == pytest.approx(100 * math.pi)
    # Cylinder bounds use the independently constrained plane normal and the
    # actual sketch origin (the in-plane frame origin is backend-defined).
    radial = [5 * math.sqrt(max(0, 1 - n * n)) for n in observed_normal]
    end = [o + 4 * n for o, n in zip(origin, observed_normal, strict=True)]
    assert body.minimum == pytest.approx(
        [min(o, e) - r for o, e, r in zip(origin, end, radial, strict=True)],
        abs=1e-5,
    )
    assert body.maximum == pytest.approx(
        [max(o, e) + r for o, e, r in zip(origin, end, radial, strict=True)],
        abs=1e-5,
    )
    _definition(backend, query, feature, "Extrusion")
    return bodies


def test_midplane_two_editable_construction_planes(
    native_case, native_session, native_query
):
    """Given: Two independently offset construction planes and their midplane.
    When: Rename one source, edit both offsets and cold reopen.
    Then: The receiving solid follows the exact retained plane IDs.
    """
    output, command = native_case("midplane_two_planes")
    path = output / "model.sc"
    query = native_query

    def check(backend, low, high, upper_name):
        _definition(backend, query, lower, "Lower")
        _definition(backend, query, upper, upper_name)
        definition = _definition(backend, query, mid, "Mid")
        assert set(_refs(definition)) == {lower, upper}
        bodies = _check_consumer(
            backend, query, sketch, feature, (0, 0, 1), [(0, 0, (low + high) / 2)]
        )
        assert set(bodies) == {"Extrusion"}
        assert bodies["Extrusion"].minimum[2] == pytest.approx((low + high) / 2)

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "lower_mm", 10)
        _parameter(backend, query, "upper_mm", 30)
        lower = _plane(backend, query, "Lower", "lower_mm")
        upper = _plane(backend, query, "Upper", "upper_mm")
        mid = _feature(
            backend,
            query,
            "construct.plane.midplane",
            a={"plane": lower},
            b={"plane": upper},
            name="Mid",
        )
        sketch, feature = _circle_body(backend, query, mid)
        check(backend, 10, 30, "Upper")
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 10, 30, "Upper")
        query(backend, "timeline.rename", {"feature": upper, "name": "Renamed"})
        for key, value, low, high in (
            ("lower_mm", 2, 2, 30),
            ("upper_mm", 50, 2, 50),
            ("lower_mm", 10, 10, 50),
            ("upper_mm", 30, 10, 30),
        ):
            _edit(backend, query, key, value)
            check(backend, low, high, "Renamed")
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, low, high, "Renamed")


@pytest.mark.parametrize("mode", ["midplane", "through_vertex", "face_offset"])
def test_plane_from_editable_stock(mode, native_case, native_session, native_query):
    """Given: One stock with an exact planar face or top vertex as a source.
    When: Edit the stock height and independent offset, then reopen.
    Then: The construction plane and downstream cylinder follow the source.
    """
    output, command = native_case(f"plane_from_stock_{mode}")
    path = output / "model.sc"
    query = native_query

    def check(backend, height, offset):
        z = height / 2 if mode == "midplane" else height
        if mode == "face_offset":
            z += offset
        definition = _definition(backend, query, plane, "Derived")
        assert definition == initial_definition
        bodies = _check_consumer(
            backend, query, sketch, feature, (0, 0, 1), [(0, 0, z)]
        )
        assert set(bodies) == {"Stock", "Extrusion"}
        stock = bodies["Stock"]
        assert stock.closed and stock.volume_mm3 == pytest.approx(1200 * height)
        assert stock.minimum == pytest.approx((100, 0, 0))
        assert stock.maximum == pytest.approx((140, 30, height))

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "height_mm", 20)
        if mode == "face_offset":
            _parameter(backend, query, "offset_mm", 5)
        _feature(
            backend,
            query,
            "solid.box",
            length=40,
            width=30,
            height="height_mm",
            corner=[100, 0, 0],
            body_name="Stock",
        )
        faces = query(backend, "model.faces", {"body": "Stock"})["faces"]
        (face,) = [item for item in faces if item.get("plane_normal") == [0, 0, 1]]
        assert face["exact"] and face["name"]
        if mode == "midplane":
            plane = _feature(
                backend,
                query,
                "construct.plane.midplane",
                a="XY",
                b={"face": face["point"]},
                name="Derived",
            )
        elif mode == "through_vertex":
            plane = _feature(
                backend,
                query,
                "construct.plane.offset",
                base="XY",
                through={"vertex": [140, 30, 20]},
                name="Derived",
            )
        else:
            plane = _feature(
                backend,
                query,
                "construct.plane.offset",
                base={
                    "face": face["point"],
                    "body": "Stock",
                    "index": face["index"],
                },
                offset="offset_mm",
                name="Derived",
            )
        initial_definition = _definition(backend, query, plane, "Derived")
        sketch, feature = _circle_body(backend, query, plane)
        check(backend, 20, 5)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 5)
        offset = 5
        for height in (35, 25, 20):
            _edit(backend, query, "height_mm", height)
            check(backend, height, offset)
            if mode == "face_offset":
                offset += 2
                _edit(backend, query, "offset_mm", offset)
                check(backend, height, offset)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, height, offset)


def test_point_intersection_average_plane_replay(
    native_case, native_session, native_query
):
    """Given: A moving plane intersection, averaged with a fixed point.
    When: Rename the intersection and independently edit its two plane inputs.
    Then: The dependent plane and cylinder follow both original feature IDs.
    """
    output, command = native_case("intersection_average_plane")
    path = output / "model.sc"
    query = native_query

    def check(backend, x, z, pin_name):
        pin_def = _definition(backend, query, pin, pin_name)
        assert set(_refs(pin_def)) == {wall, lid}
        average_def = _definition(backend, query, average, "Average")
        assert set(_refs(average_def)) == {pin}
        plane_def = _definition(backend, query, plane, "Derived")
        assert set(_refs(plane_def)) == {average}
        # A plane through the average parallel to the moving YZ wall
        # would not expose the averaged Z. Two downstream sketches expose
        # X and Z independently through perpendicular standard bases.
        bodies = _check_consumer(
            backend, query, sketch, feature, (0, 0, 1), [(0, 0, z / 2)]
        )
        assert set(bodies) == {"Extrusion", "XProbe"}
        frame = query(backend, "sketch.inspect", {"sketch": x_sketch})["plane"]
        assert frame["origin"][0] == pytest.approx(x / 2)
        assert abs(_cross(frame["x_dir"], frame["y_dir"])[0]) == pytest.approx(1)
        assert bodies["XProbe"].closed
        assert bodies["XProbe"].volume_mm3 == pytest.approx(100 * math.pi)
        _definition(backend, query, x_feature, "XProbe")

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "x_mm", 20)
        _parameter(backend, query, "z_mm", 30)
        wall = _plane(backend, query, "Wall", "x_mm", base="YZ")
        lid = _plane(backend, query, "Lid", "z_mm")
        pin = _feature(
            backend,
            query,
            "construct.point.three_planes",
            a={"plane": wall},
            b="XZ",
            c={"plane": lid},
            name="Pin",
        )
        average = _feature(
            backend,
            query,
            "construct.point.average",
            points=[{"construct_point": str(pin)}, {"point": [0, 0, 0]}],
            name="Average",
        )
        plane = _feature(
            backend,
            query,
            "construct.plane.offset",
            base="XY",
            through={"construct_point": str(average)},
            name="Derived",
        )
        x_plane = _feature(
            backend,
            query,
            "construct.plane.offset",
            base="YZ",
            through={"construct_point": str(average)},
            name="XDerived",
        )
        sketch, feature = _circle_body(backend, query, plane)
        x_sketch = query(
            backend, "sketch.create", {"plane": x_plane, "name": "XProfile"}
        )["sketch"]
        query(backend, "sketch.circle.center", {"center": [0, 0], "radius": 5})
        query(backend, "sketch.finish", {})
        x_feature = _feature(
            backend,
            query,
            "solid.extrude",
            sketch=x_sketch,
            distance=4,
            operation="new",
            name="XProbe",
            body_name="XProbe",
        )
        check(backend, 20, 30, "Pin")
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 30, "Pin")
        query(backend, "timeline.rename", {"feature": pin, "name": "Peg"})
        for key, value, x, z in (
            ("x_mm", 40, 40, 30),
            ("z_mm", 50, 40, 50),
            ("x_mm", 20, 20, 50),
            ("z_mm", 30, 20, 30),
        ):
            _edit(backend, query, key, value)
            check(backend, x, z, "Peg")
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, x, z, "Peg")


def test_axis_point_plane_replay(native_case, native_session, native_query):
    """Given: A positioned two-point axis and a separate construction point.
    When: Rename both sources and edit the point to rotate the derived plane.
    Then: The same cylinder follows the plane and exact dependencies.
    """
    output, command = native_case("axis_point_plane")
    path = output / "model.sc"
    query = native_query

    def check(backend, rotated, axis_name, point_name):
        _definition(backend, query, axis, axis_name)
        _definition(backend, query, pin, point_name)
        definition = _definition(backend, query, plane, "Fence")
        assert set(_refs(definition)) == {axis, pin}
        normal = (1, 0, 0) if rotated else (0, 1, 0)
        third = (5, 16, 7) if rotated else (15, 6, 7)
        bodies = _check_consumer(
            backend, query, sketch, feature, normal, [(5, 6, 7), (5, 6, 17), third]
        )
        assert set(bodies) == {"Extrusion"}

    with native_session(output, command, role="build") as backend:
        axis = _feature(
            backend,
            query,
            "construct.axis.two_points",
            a={"point": [5, 6, 7]},
            b={"point": [5, 6, 17]},
            name="Spine",
        )
        pin = _feature(
            backend,
            query,
            "construct.point.vertex",
            point={"point": [15, 6, 7]},
            name="Pin",
        )
        plane = _feature(
            backend,
            query,
            "construct.plane.axis_point",
            axis={"axis": str(axis)},
            point={"construct_point": str(pin)},
            name="Fence",
        )
        sketch, feature = _circle_body(backend, query, plane)
        check(backend, False, "Spine", "Pin")
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, False, "Spine", "Pin")
        query(backend, "timeline.rename", {"feature": axis, "name": "Mast"})
        query(backend, "timeline.rename", {"feature": pin, "name": "Peg"})
        for rotated in (True, False, True):
            point = [5, 16, 7] if rotated else [15, 6, 7]
            query(
                backend,
                "timeline.edit",
                {"feature": pin, "set": {"def.point": {"type": "point", "p": point}}},
            )
            check(backend, rotated, "Mast", "Peg")
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, rotated, "Mast", "Peg")


def test_axis_point_degenerate_refusal(native_case, native_session, native_query):
    """Given: One exact origin axis and a point lying on that axis.
    When: Attempt to construct a plane through both.
    Then: The degenerate request fails without leaving a feature or material.
    """
    output, command = native_case("axis_point_degenerate")
    query = native_query
    with native_session(output, command, role="build") as backend:
        before = query(
            backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
        )
        with pytest.raises(ForgeError, match="point is on the axis"):
            _feature(
                backend,
                query,
                "construct.plane.axis_point",
                axis={"axis": "Z"},
                point={"point": [0, 0, 50]},
                name="Degenerate",
            )
        after = query(
            backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
        )
        assert after["timeline"] == before["timeline"]
        assert after["bodies"] == before["bodies"]
        assert after["params"] == before["params"]
        assert backend.measure() == ()


@pytest.mark.parametrize("selection", ["Lower", "Upper"])
def test_named_face_midplane_disambiguates_shared_point(
    selection, native_case, native_session, native_query
):
    """Given: Two distinct named faces initially meeting at the same point.
    When: Construct a midplane using the saved face reference and edit both.
    Then: The receiving solid follows the intended face, not the nearest pick.
    """
    output, command = native_case(f"named_face_midplane_{selection}")
    path = output / "model.sc"
    query = native_query

    def check(backend, lower_height, upper_z):
        definition = _definition(backend, query, plane, "Mid")
        assert definition["plane"]["b"]["name"] == face_name
        height = lower_height if selection == "Lower" else upper_z
        bodies = _check_consumer(
            backend, query, sketch, feature, (0, 0, 1), [(0, 0, height / 2)]
        )
        assert set(bodies) == {"Lower", "Upper", "Extrusion"}
        assert bodies["Lower"].volume_mm3 == pytest.approx(400 * lower_height)
        assert bodies["Upper"].volume_mm3 == pytest.approx(800)
        assert bodies["Lower"].maximum[2] == pytest.approx(lower_height)
        assert bodies["Upper"].minimum[2] == pytest.approx(upper_z)

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "lower_mm", 20)
        _parameter(backend, query, "upper_mm", 20)
        for name, height, corner in (
            ("Lower", "lower_mm", [100, 0, 0]),
            ("Upper", 2, [100, 0, "upper_mm"]),
        ):
            _feature(
                backend,
                query,
                "solid.box",
                length=20,
                width=20,
                height=height,
                corner=corner,
                body_name=name,
            )
        faces = {}
        for name, normal in (("Lower", 1), ("Upper", -1)):
            (face,) = [
                item
                for item in query(backend, "model.faces", {"body": name})["faces"]
                if item.get("plane_normal") == [0, 0, normal]
            ]
            assert face["exact"] and face["name"]
            picked = query(
                backend,
                "inspect.classify_points",
                {"body": name, "points": [[110, 10, 20]]},
            )["results"][0]
            assert picked["class"] == "on" and picked["face"] == face["name"]
            faces[name] = face["name"]
        assert faces["Lower"] != faces["Upper"]
        face_name = faces[selection]
        plane = _feature(
            backend,
            query,
            "construct.plane.midplane",
            a="XY",
            b={"type": "face", "at": [110, 10, 20], "name": face_name},
            name="Mid",
        )
        sketch, feature = _circle_body(backend, query, plane)
        check(backend, 20, 20)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 20)
        for key, value, low, high in (
            ("lower_mm", 30, 30, 20),
            ("upper_mm", 40, 30, 40),
            ("lower_mm", 20, 20, 40),
            ("upper_mm", 20, 20, 20),
        ):
            _edit(backend, query, key, value)
            check(backend, low, high)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, low, high)

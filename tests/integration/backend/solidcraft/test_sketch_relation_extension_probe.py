"""Measure additional sketch relationships on pinned SolidCraft 0.61.

Direct-command research only. This module is not a public CBPF contract.
"""

import math

import pytest

from cbpf.shared.diagnostics import ForgeError


def _parameter(backend, query, name, value):
    query(
        backend,
        "parameters.add",
        {"name": name, "expression": value, "unit": "mm"},
    )


def _edit(backend, query, name, value):
    changed = query(backend, "parameters.change", {"name": name, "expression": value})
    assert changed["errors"] == []


def _sketch(backend, query):
    return query(backend, "sketch.create", {"plane": "XY", "name": "Profile"})["sketch"]


def _line(backend, query, start, end):
    (curve,) = query(
        backend,
        "sketch.line",
        {
            "points": [start, end],
            "construction": True,
            "infer": False,
            "connect": False,
        },
    )["curves"]
    return curve


def _circle(backend, query, center, radius):
    (curve,) = query(
        backend, "sketch.circle.center", {"center": center, "radius": radius}
    )["curves"]
    return curve


def _fix(backend, query, *points):
    query(backend, "sketch.constraint.fix", {"entities": list(points), "fixed": True})


def _relation(backend, query, kind, a, b):
    result = query(
        backend,
        f"sketch.constraint.{kind}",
        {"a": a, "b": b, "if_redundant": "refuse"},
    )
    assert result["sketch"]["solved"] is True
    assert not result.get("redundant", False)
    return result


def _dimension(backend, query, entities, kind, value):
    result = query(
        backend,
        "sketch.dimension",
        {
            "entities": entities,
            "type": kind,
            "value": value,
            "scale_sketch": False,
            "if_redundant": "refuse",
        },
    )
    assert result["sketch"]["solved"] is True
    assert not result.get("driven", False)
    assert result["param"]
    return result


def _align(backend, query, line, mode):
    result = query(
        backend,
        "sketch.constraint.horizontal_vertical",
        {"line": line, "mode": mode, "if_redundant": "refuse"},
    )
    assert result["sketch"]["solved"] is True
    return result["constraint"]


def _inspect(backend, query, sketch):
    row = query(backend, "sketch.inspect", {"sketch": sketch})
    assert row["dof"] == 0, row
    assert row["fully_constrained"] is True
    assert row["failing"] == []
    return row


def _curves(row):
    return {curve["id"]: curve for curve in row["curves"]}


def _constraint(row, identity, kind):
    (constraint,) = [item for item in row["constraints"] if item["id"] == identity]
    assert constraint["type"] == kind, constraint
    return constraint


def _index(row, group, identity):
    (index,) = [
        index for index, item in enumerate(row[group]) if item["id"] == identity
    ]
    return index


def _assert_circle_body(backend, query, sketch, circle, feature, center, radius):
    row = _inspect(backend, query, sketch)
    curve = _curves(row)[circle]
    assert curve["type"] == "circle"
    assert curve["construction"] is False
    assert curve["center_at"] == pytest.approx(center, abs=1e-6)
    assert curve["radius"] == pytest.approx(radius)
    (body,) = backend.measure()
    x, y = center
    assert body.name == "Cylinder"
    assert body.closed
    assert body.minimum == pytest.approx((x - radius, y - radius, 0), abs=1e-6)
    assert body.maximum == pytest.approx((x + radius, y + radius, 5), abs=1e-6)
    assert body.volume_mm3 == pytest.approx(5 * math.pi * radius**2)
    feature_row = query(backend, "timeline.inspect", {"feature": feature})
    assert feature_row["id"] == feature and feature_row["name"] == "Extrusion"
    return row


def _extrude(backend, query, sketch, profile=None, body_name="Cylinder"):
    query(backend, "sketch.finish", {})
    params = {
        "sketch": sketch,
        "distance": 5,
        "operation": "new",
        "body_name": body_name,
        "name": "Extrusion",
    }
    if profile is not None:
        params["profiles"] = [{"curves": list(profile)}]
    return query(backend, "solid.extrude", params)["feature"]


def _contour(backend, query, points, *, closed=True):
    return query(
        backend,
        "sketch.line",
        {"points": points, "closed": closed, "infer": False, "connect": False},
    )["curves"]


@pytest.mark.parametrize("kind", ["perpendicular", "tangent"])
@pytest.mark.parametrize("reverse", [False, True])
def test_line_round_relations(kind, reverse, native_case, native_session, native_query):
    """Given: A fixed construction line and a distinct freely placed circle.
    When: Apply a line-round relation in either order and edit the circle size.
    Then: The exact relation and fully constrained cylinder survive reopening.
    """
    output, command = native_case(f"line_round_{kind}_{reverse}")
    path = output / "model.sc"
    query = native_query

    def check(backend, x, radius):
        y = radius if kind == "tangent" else 0
        row = _assert_circle_body(
            backend, query, sketch, circle, feature, (x, y), radius
        )
        curves = _curves(row)
        assert set(curves) == {guide, circle}
        line = curves[guide]
        assert line["construction"] is True
        assert line["start_at"] == pytest.approx((-10, 0), abs=1e-6)
        assert line["end_at"] == pytest.approx((40, 0), abs=1e-6)
        relation = _constraint(row, relation_id, kind)
        assert {relation["a"], relation["b"]} == {
            _index(row, "curves", guide),
            _index(row, "curves", circle),
        }

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "cx_mm", 20)
        _parameter(backend, query, "radius_mm", 5)
        sketch = _sketch(backend, query)
        guide = _line(backend, query, (-10, 0), (40, 0))
        _fix(backend, query, f"{guide}.start", f"{guide}.end")
        circle = _circle(backend, query, (19, 8), 6)
        a, b = (circle, guide) if reverse else (guide, circle)
        relation_id = _relation(backend, query, kind, a, b)["constraint"]
        _dimension(backend, query, [circle], "radius", "radius_mm")
        _dimension(
            backend, query, ["origin", f"{circle}.center"], "horizontal", "cx_mm"
        )
        feature = _extrude(backend, query, sketch)
        check(backend, 20, 5)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 5)
        for key, value, x, radius in (
            ("cx_mm", 25, 25, 5),
            ("radius_mm", 8, 25, 8),
            ("cx_mm", 20, 20, 8),
            ("radius_mm", 5, 20, 5),
        ):
            _edit(backend, query, key, value)
            check(backend, x, radius)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, x, radius)


@pytest.mark.parametrize("reverse", [False, True])
def test_collinear_line_replay(reverse, native_case, native_session, native_query):
    """Given: A fixed guide and an independent near-collinear line.
    When: Constrain collinearity and edit its start coordinate and length.
    Then: Both endpoints stay on the guide's supporting line after reopening.
    """
    output, command = native_case(f"collinear_{reverse}")
    path = output / "model.sc"
    query = native_query

    def check(backend, x, length):
        row = _inspect(backend, query, sketch)
        curves = _curves(row)
        assert set(curves) == {guide, dependent}
        assert curves[guide]["start_at"] == pytest.approx((-10, 4), abs=1e-6)
        assert curves[guide]["end_at"] == pytest.approx((40, 4), abs=1e-6)
        assert curves[dependent]["start_at"] == pytest.approx((x, 4), abs=1e-6)
        assert curves[dependent]["end_at"] == pytest.approx((x + length, 4), abs=1e-6)
        relation = _constraint(row, relation_id, "collinear")
        assert {relation["a"], relation["b"]} == {
            _index(row, "curves", guide),
            _index(row, "curves", dependent),
        }
        assert backend.measure() == ()

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "start_mm", 20)
        _parameter(backend, query, "length_mm", 10)
        sketch = _sketch(backend, query)
        guide = _line(backend, query, (-10, 4), (40, 4))
        _fix(backend, query, f"{guide}.start", f"{guide}.end")
        dependent = _line(backend, query, (19, 5), (28, 6))
        a, b = (dependent, guide) if reverse else (guide, dependent)
        relation_id = _relation(backend, query, "collinear", a, b)["constraint"]
        _dimension(backend, query, [dependent], "length", "length_mm")
        _dimension(
            backend, query, ["origin", f"{dependent}.start"], "horizontal", "start_mm"
        )
        query(backend, "sketch.finish", {})
        check(backend, 20, 10)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 10)
        for key, value, x, length in (
            ("start_mm", 25, 25, 10),
            ("length_mm", 15, 25, 15),
            ("start_mm", 20, 20, 15),
            ("length_mm", 10, 20, 10),
        ):
            _edit(backend, query, key, value)
            check(backend, x, length)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, x, length)


@pytest.mark.parametrize("reverse", [False, True])
def test_point_midpoint_replay(reverse, native_case, native_session, native_query):
    """Given: A dimensioned guide and a circle with an independent radius.
    When: Relate the circle center to the exact guide midpoint and edit length.
    Then: The cylinder follows half the guide length with stable identities.
    """
    output, command = native_case(f"point_midpoint_{reverse}")
    path = output / "model.sc"
    query = native_query

    def check(backend, length, radius):
        row = _assert_circle_body(
            backend, query, sketch, circle, feature, (length / 2, 10), radius
        )
        curves = _curves(row)
        assert set(curves) == {guide, circle}
        assert curves[guide]["start_at"] == pytest.approx((0, 10), abs=1e-6)
        assert curves[guide]["end_at"] == pytest.approx((length, 10), abs=1e-6)
        relation = _constraint(row, relation_id, "midpoint")
        assert relation["l"] == _index(row, "curves", guide)
        assert relation["p"] == _index(row, "points", curves[circle]["center"])

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "length_mm", 40)
        _parameter(backend, query, "radius_mm", 5)
        sketch = _sketch(backend, query)
        guide = _line(backend, query, (0, 10), (39, 10.4))
        _fix(backend, query, f"{guide}.start")
        _align(backend, query, guide, "horizontal")
        _dimension(backend, query, [guide], "length", "length_mm")
        circle = _circle(backend, query, (21, 12), 6)
        a, b = (guide, f"{circle}.center") if reverse else (f"{circle}.center", guide)
        relation_id = _relation(backend, query, "midpoint", a, b)["constraint"]
        _dimension(backend, query, [circle], "radius", "radius_mm")
        feature = _extrude(backend, query, sketch)
        check(backend, 40, 5)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 40, 5)
        for key, value, length, radius in (
            ("length_mm", 60, 60, 5),
            ("radius_mm", 8, 60, 8),
            ("length_mm", 40, 40, 8),
            ("radius_mm", 5, 40, 5),
        ):
            _edit(backend, query, key, value)
            check(backend, length, radius)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, length, radius)


def test_midpoint_self_endpoint_refused(native_case, native_session, native_query):
    """Given: A construction line with separate original endpoints.
    When: Constrain one of its own endpoints to its midpoint.
    Then: The invalid collapsing relation leaves the sketch unchanged.
    """
    output, command = native_case("midpoint_self_endpoint")
    query = native_query
    with native_session(output, command, role="build") as backend:
        sketch = _sketch(backend, query)
        guide = _line(backend, query, (0, 10), (40, 10))
        before = query(backend, "sketch.inspect", {"sketch": sketch})
        with pytest.raises(ForgeError, match="own end"):
            _relation(backend, query, "midpoint", f"{guide}.start", guide)
        after = query(backend, "sketch.inspect", {"sketch": sketch})
        assert after["curves"] == before["curves"]
        assert after["points"] == before["points"]
        assert after["constraints"] == before["constraints"]
        assert after["dof"] == before["dof"]


@pytest.mark.parametrize("kind", ["perpendicular", "tangent"])
def test_line_round_original_contour(kind, native_case, native_session, native_query):
    """Given: A closed original contour and a separate circle outside its span.
    When: Relate a contour side to the circle and extrude only the circle.
    Then: Existing closed seed families support the relation without a guide.
    """
    output, command = native_case(f"closed_line_round_{kind}")
    path = output / "model.sc"
    query = native_query

    def check(backend, x, radius):
        y = radius if kind == "tangent" else 0
        row = _assert_circle_body(
            backend, query, sketch, circle, feature, (x, y), radius
        )
        curves = _curves(row)
        assert set(curves) == {*contour, circle}
        for index, identity in enumerate(contour):
            line = curves[identity]
            assert line["construction"] is False
            assert line["start_at"] == pytest.approx(points[index], abs=1e-6)
            assert line["end_at"] == pytest.approx(
                points[(index + 1) % len(points)], abs=1e-6
            )
        relation = _constraint(row, relation_id, kind)
        assert {relation["a"], relation["b"]} == {
            _index(row, "curves", contour[0]),
            _index(row, "curves", circle),
        }

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "cx_mm", 60)
        _parameter(backend, query, "radius_mm", 5)
        sketch = _sketch(backend, query)
        points = [(-10, 0), (40, 0), (40, -20), (-10, -20)]
        contour = _contour(backend, query, points)
        assert len(contour) == 4
        _fix(backend, query, *(f"{line}.start" for line in contour))
        circle = _circle(backend, query, (59, 8), 6)
        relation_id = _relation(backend, query, kind, contour[0], circle)["constraint"]
        _dimension(backend, query, [circle], "radius", "radius_mm")
        _dimension(
            backend, query, ["origin", f"{circle}.center"], "horizontal", "cx_mm"
        )
        feature = _extrude(backend, query, sketch, (circle,))
        check(backend, 60, 5)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 60, 5)
        for key, value, x, radius in (
            ("cx_mm", 65, 65, 5),
            ("radius_mm", 8, 65, 8),
            ("cx_mm", 60, 60, 8),
            ("radius_mm", 5, 60, 5),
        ):
            _edit(backend, query, key, value)
            check(backend, x, radius)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, x, radius)


def test_open_chain_original_midpoint(native_case, native_session, native_query):
    """Given: One original open chain whose last point lies near an earlier side.
    When: Drive the first two lengths and constrain the final point to midpoint.
    Then: The exact original point and line follow the dimensions without helpers.
    """
    output, command = native_case("open_chain_original_midpoint")
    path = output / "model.sc"
    query = native_query

    def check(backend, width, height):
        row = _inspect(backend, query, sketch)
        curves = _curves(row)
        assert set(curves) == set(chain)
        points = [(0, 0), (width, 0), (width, height), (width / 2, 0)]
        for index, identity in enumerate(chain):
            line = curves[identity]
            assert line["construction"] is False
            assert line["start_at"] == pytest.approx(points[index], abs=1e-6)
            assert line["end_at"] == pytest.approx(points[index + 1], abs=1e-6)
            if index < len(chain) - 1:
                assert line["end"] == curves[chain[index + 1]]["start"]
        relation = _constraint(row, relation_id, "midpoint")
        assert relation["l"] == _index(row, "curves", chain[0])
        assert relation["p"] == _index(row, "points", curves[chain[-1]]["end"])
        assert backend.measure() == ()

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "width_mm", 40)
        _parameter(backend, query, "height_mm", 10)
        sketch = _sketch(backend, query)
        chain = _contour(
            backend, query, [(0, 0), (39, 0.5), (40, 12), (21, 2)], closed=False
        )
        assert len(chain) == 3
        _fix(backend, query, f"{chain[0]}.start")
        _align(backend, query, chain[0], "horizontal")
        _align(backend, query, chain[1], "vertical")
        relation_id = _relation(
            backend, query, "midpoint", f"{chain[-1]}.end", chain[0]
        )["constraint"]
        _dimension(backend, query, [chain[0]], "length", "width_mm")
        _dimension(backend, query, [chain[1]], "length", "height_mm")
        query(backend, "sketch.finish", {})
        check(backend, 40, 10)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 40, 10)
        for key, value, width, height in (
            ("width_mm", 60, 60, 10),
            ("height_mm", 15, 60, 15),
            ("width_mm", 40, 40, 15),
            ("height_mm", 10, 40, 10),
        ):
            _edit(backend, query, key, value)
            check(backend, width, height)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, width, height)


def test_collinear_original_contours(native_case, native_session, native_query):
    """Given: Two disjoint closed contours, one fixed and one dimensioned.
    When: Relate their original bottom sides by collinearity and edit size.
    Then: The selected rectangle extrudes with independent width and height.
    """
    output, command = native_case("collinear_original_contours")
    path = output / "model.sc"
    query = native_query

    def check(backend, x, width, height):
        row = _inspect(backend, query, sketch)
        curves = _curves(row)
        assert set(curves) == {*fixed, *moving}
        expected = [(x, 4), (x + width, 4), (x + width, 4 + height), (x, 4 + height)]
        for contour, points in ((fixed, fixed_points), (moving, expected)):
            for index, identity in enumerate(contour):
                line = curves[identity]
                assert line["construction"] is False
                assert line["start_at"] == pytest.approx(points[index], abs=1e-6)
                assert line["end_at"] == pytest.approx(
                    points[(index + 1) % len(points)], abs=1e-6
                )
        relation = _constraint(row, relation_id, "collinear")
        assert {relation["a"], relation["b"]} == {
            _index(row, "curves", fixed[0]),
            _index(row, "curves", moving[0]),
        }
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(width * height * 5)
        assert body.minimum == pytest.approx((x, 4, 0), abs=1e-6)
        assert body.maximum == pytest.approx((x + width, 4 + height, 5), abs=1e-6)
        feature_row = query(backend, "timeline.inspect", {"feature": feature})
        assert feature_row["id"] == feature and feature_row["name"] == "Extrusion"

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "start_mm", 30)
        _parameter(backend, query, "width_mm", 10)
        _parameter(backend, query, "height_mm", 12)
        sketch = _sketch(backend, query)
        fixed_points = [(0, 4), (20, 4), (20, -6), (0, -6)]
        fixed = _contour(backend, query, fixed_points)
        _fix(backend, query, *(f"{line}.start" for line in fixed))
        moving = _contour(
            backend, query, [(29, 4.7), (39, 5.1), (40, 14.4), (28.7, 14)]
        )
        relation_id = _relation(
            backend, query, "collinear", fixed[0], moving[0]
        )["constraint"]
        for index, mode in ((1, "vertical"), (2, "horizontal"), (3, "vertical")):
            _align(backend, query, moving[index], mode)
        _dimension(backend, query, [moving[0]], "length", "width_mm")
        _dimension(backend, query, [moving[1]], "length", "height_mm")
        _dimension(
            backend, query, ["origin", f"{moving[0]}.start"], "horizontal", "start_mm"
        )
        feature = _extrude(backend, query, sketch, moving, "Plate")
        check(backend, 30, 10, 12)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 30, 10, 12)
        for key, value, x, width, height in (
            ("start_mm", 35, 35, 10, 12),
            ("width_mm", 15, 35, 15, 12),
            ("height_mm", 8, 35, 15, 8),
            ("start_mm", 30, 30, 15, 8),
        ):
            _edit(backend, query, key, value)
            check(backend, x, width, height)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, x, width, height)


@pytest.mark.parametrize("seed_sign", [-1, 1])
def test_negative_coordinate_is_sided_distance(
    seed_sign, native_case, native_session, native_query
):
    """Given: A free endpoint on either side of the sketch origin.
    When: Assign a negative expression to its horizontal distance dimension.
    Then: The backend flips the seed side and stores a positive magnitude.
    """
    output, command = native_case(f"negative_coordinate_{seed_sign}")
    path = output / "model.sc"
    query = native_query

    def check(backend, magnitude):
        row = _inspect(backend, query, sketch)
        curve = _curves(row)[line]
        assert curve["start_at"] == pytest.approx((0, 10), abs=1e-6)
        assert curve["end_at"] == pytest.approx((-seed_sign * magnitude, 15), abs=1e-6)
        assert backend.measure() == ()

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "coordinate_mm", -8)
        sketch = _sketch(backend, query)
        line = _line(backend, query, (0, 10), (seed_sign * 12, 14))
        _fix(backend, query, f"{line}.start")
        _dimension(backend, query, ["origin", f"{line}.end"], "vertical", 15)
        result = _dimension(
            backend, query, ["origin", f"{line}.end"], "horizontal", "coordinate_mm"
        )
        assert result["measured"] == pytest.approx(8)
        assert "".join(result["expression"].split()) == "-(coordinate_mm)"
        query(backend, "sketch.finish", {})
        check(backend, 8)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 8)
        for magnitude in (12, 4, 8):
            _edit(backend, query, "coordinate_mm", -magnitude)
            check(backend, magnitude)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, magnitude)

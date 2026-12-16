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
    changed = query(
        backend, "parameters.change", {"name": name, "expression": value}
    )
    assert changed["errors"] == []


def _sketch(backend, query):
    return query(backend, "sketch.create", {"plane": "XY", "name": "Profile"})[
        "sketch"
    ]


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
    query(
        backend, "sketch.constraint.fix", {"entities": list(points), "fixed": True}
    )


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


def _extrude(backend, query, sketch):
    query(backend, "sketch.finish", {})
    return query(
        backend,
        "solid.extrude",
        {
            "sketch": sketch,
            "distance": 5,
            "operation": "new",
            "body_name": "Cylinder",
            "name": "Extrusion",
        },
    )["feature"]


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
        _dimension(backend, query, ["origin", f"{circle}.center"], "horizontal", "cx_mm")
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

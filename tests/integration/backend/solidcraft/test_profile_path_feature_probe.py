"""Measure profile/path solid operations on pinned SolidCraft 0.61.

Direct-command research only; not public CBPF acceptance.
"""

import math

import pytest

from cbpf.shared.diagnostics import ForgeError


def _parameter(backend, query, name, value, unit="mm"):
    query(
        backend,
        "parameters.add",
        {"name": name, "expression": value, "unit": unit},
    )


def _edit(backend, query, name, value):
    changed = query(backend, "parameters.change", {"name": name, "expression": value})
    assert changed["errors"] == []


def _sketch(backend, query, plane, name):
    return query(backend, "sketch.create", {"plane": plane, "name": name})["sketch"]


def _dimension(backend, query, curves, kind, value):
    result = query(
        backend,
        "sketch.dimension",
        {
            "entities": curves,
            "type": kind,
            "value": value,
            "scale_sketch": False,
            "if_redundant": "refuse",
        },
    )
    assert result["sketch"]["solved"] is True
    assert not result.get("driven", False)


def _path(backend, query):
    sketch = _sketch(backend, query, "XZ", "Guide")
    (curve,) = query(
        backend,
        "sketch.line",
        {"points": [[0, 0], [0.2, -19]], "infer": False, "connect": False},
    )["curves"]
    query(
        backend,
        "sketch.constraint.fix",
        {"entities": [f"{curve}.start"], "fixed": True},
    )
    query(
        backend,
        "sketch.constraint.horizontal_vertical",
        {"line": curve, "mode": "vertical", "if_redundant": "refuse"},
    )
    _dimension(backend, query, [curve], "length", "length_mm")
    query(backend, "sketch.finish", {})
    return sketch, curve


def _check_path(backend, query, sketch, curve, length):
    row = query(backend, "sketch.inspect", {"sketch": sketch})
    assert row["dof"] == 0
    (line,) = row["curves"]
    assert line["id"] == curve
    assert line["start_at"] == pytest.approx((0, 0), abs=1e-6)
    assert line["end_at"] == pytest.approx((0, -length), abs=1e-6)


def _definition(backend, query, identity):
    row = query(backend, "timeline.inspect", {"feature": identity})
    assert row["id"] == identity and row["name"] == "Result"
    return row["definition"]


def _body(backend, volume, minimum, maximum):
    (body,) = backend.measure()
    assert body.name == "Result" and body.closed
    assert body.volume_mm3 == pytest.approx(volume, rel=1e-5)
    assert body.minimum == pytest.approx(minimum, abs=1e-5)
    assert body.maximum == pytest.approx(maximum, abs=1e-5)


@pytest.mark.parametrize("kind", ["circle", "scaled_rectangle"])
def test_straight_sweep_replay(kind, native_case, native_session, native_query):
    """Given: A closed profile and an independent straight dimensioned path.
    When: Sweep and edit the path length and section radius or end scale.
    Then: The exact path/profile dependencies and analytic solid persist.
    """
    output, command = native_case(f"straight_sweep_{kind}")
    path = output / "model.sc"
    query = native_query

    def check(backend, length, size):
        _check_path(backend, query, guide, line, length)
        definition = _definition(backend, query, result)
        assert definition["sketch"] == profile
        assert definition["path_sketch"] == guide
        assert definition["path"] == [line]
        observed = query(backend, "sketch.inspect", {"sketch": profile})
        assert [curve["id"] for curve in observed["curves"]] == profile_curves
        if kind == "circle":
            assert observed["curves"][0]["radius"] == pytest.approx(size)
            volume, x, y = math.pi * size**2 * length, size, size
        else:
            volume = 24 * length * (1 + size + size**2) / 3
            x, y = 2 * max(1, size), 3 * max(1, size)
        _body(backend, volume, (-x, -y, 0), (x, y, length))

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "length_mm", 20)
        profile = _sketch(backend, query, "XY", "Section")
        options = {}
        if kind == "circle":
            _parameter(backend, query, "size_mm", 5)
            (curve,) = query(
                backend, "sketch.circle.center", {"center": [0, 0], "radius": 4}
            )["curves"]
            query(
                backend,
                "sketch.constraint.fix",
                {"entities": [f"{curve}.center"], "fixed": True},
            )
            _dimension(backend, query, [curve], "radius", "size_mm")
            profile_curves = [curve]
            initial = 5
            size_parameter = "size_mm"
            edited = 7
        else:
            _parameter(backend, query, "scale_factor", 2, "")
            profile_curves = query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [-2, -3], "p1": [2, 3]},
            )["curves"]
            options["scale"] = "scale_factor"
            initial = 2
            size_parameter = "scale_factor"
            edited = 0.5
        query(backend, "sketch.finish", {})
        guide, line = _path(backend, query)
        result = query(
            backend,
            "solid.sweep",
            {
                "sketch": profile,
                "path_sketch": guide,
                "path": [line],
                "operation": "new",
                "name": "Result",
                "body_name": "Result",
                **options,
            },
        )["feature"]
        check(backend, 20, initial)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, initial)
        for key, value, length, size in (
            ("length_mm", 35, 35, initial),
            (size_parameter, edited, 35, edited),
            ("length_mm", 20, 20, edited),
            (size_parameter, initial, 20, initial),
        ):
            _edit(backend, query, key, value)
            check(backend, length, size)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, length, size)


@pytest.mark.parametrize("hollow", [False, True])
def test_straight_pipe_replay(hollow, native_case, native_session, native_query):
    """Given: One dimensioned path with editable outer diameter and optional wall.
    When: Change length, diameter and wall independently and cold reopen.
    Then: The same exact path produces the analytic solid or hollow section.
    """
    output, command = native_case(f"straight_pipe_{hollow}")
    path = output / "model.sc"
    query = native_query

    def check(backend, length, diameter, wall):
        _check_path(backend, query, guide, line, length)
        definition = _definition(backend, query, result)
        assert definition["path_sketch"] == guide
        assert definition["path"] == [line]
        outer = diameter / 2
        inner = outer - wall if hollow else 0
        _body(
            backend,
            math.pi * (outer**2 - inner**2) * length,
            (-outer, -outer, 0),
            (outer, outer, length),
        )
        classes = query(
            backend,
            "inspect.classify_points",
            {"body": "Result", "points": [[0, 0, length / 2]]},
        )["results"]
        assert classes[0]["class"] == ("outside" if hollow else "inside")

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "length_mm", 20)
        _parameter(backend, query, "diameter_mm", 10)
        options = {}
        if hollow:
            _parameter(backend, query, "wall_mm", 2)
            options["wall"] = "wall_mm"
        guide, line = _path(backend, query)
        result = query(
            backend,
            "solid.pipe",
            {
                "path_sketch": guide,
                "path": [line],
                "diameter": "diameter_mm",
                "operation": "new",
                "name": "Result",
                "body_name": "Result",
                **options,
            },
        )["feature"]
        check(backend, 20, 10, 2)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 20, 10, 2)
        _edit(backend, query, "length_mm", 35)
        check(backend, 35, 10, 2)
        _edit(backend, query, "diameter_mm", 14)
        check(backend, 35, 14, 2)
        wall = 2
        if hollow:
            wall = 3
            _edit(backend, query, "wall_mm", wall)
            check(backend, 35, 14, wall)
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 35, 14, wall)


@pytest.mark.parametrize("section_kind", ["custom", "builtin"])
def test_coil_independent_pitch_and_turns(
    section_kind, native_case, native_session, native_query
):
    """Given: A custom or circular section and editable helix inputs.
    When: Edit pitch and fractional turns independently and cold reopen.
    Then: The original section/feature and screw-sweep volume are retained.
    """
    output, command = native_case(f"{section_kind}_coil_pitch_turns")
    path = output / "model.sc"
    query = native_query

    def check(backend, pitch, turns):
        definition = _definition(backend, query, result)
        if section_kind == "custom":
            assert definition["sketch"] == section
            row = query(backend, "sketch.inspect", {"sketch": section})
            assert [item["id"] for item in row["curves"]] == curves
        area, centroid, reach = (
            (1, 10.5, 0.5) if section_kind == "custom" else (math.pi, 20, 1)
        )
        (body,) = backend.measure()
        assert body.name == "Result" and body.closed
        assert body.volume_mm3 == pytest.approx(
            2 * math.pi * turns * area * centroid, rel=1e-3
        )
        assert body.minimum[2] == pytest.approx(-reach, abs=1e-5)
        assert body.maximum[2] == pytest.approx(turns * pitch + reach, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "pitch_mm", 8)
        _parameter(backend, query, "turns_count", 3, "")
        options = {}
        if section_kind == "custom":
            section = _sketch(backend, query, "YZ", "Section")
            curves = query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [10, -0.5], "p1": [11, 0.5]},
            )["curves"]
            query(backend, "sketch.finish", {})
            options["sketch"] = section
        else:
            options.update(diameter=40, section_size=2)
        result = query(
            backend,
            "solid.coil",
            {
                **options,
                "revolutions": "turns_count",
                "pitch": "pitch_mm",
                "operation": "new",
                "name": "Result",
                "body_name": "Result",
            },
        )["feature"]
        check(backend, 8, 3)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend, 8, 3)
        for key, value, pitch, turns in (
            ("pitch_mm", 12, 12, 3),
            ("turns_count", 2.5, 12, 2.5),
            ("pitch_mm", 8, 8, 2.5),
            ("turns_count", 3, 8, 3),
        ):
            _edit(backend, query, key, value)
            check(backend, pitch, turns)
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            check(backend, pitch, turns)


@pytest.mark.parametrize("wall", [0, 5, 6])
def test_pipe_invalid_wall_atomic(wall, native_case, native_session, native_query):
    """Given: A valid straight path and outside diameter of 10 mm.
    When: Request a nonpositive or too-large hollow wall.
    Then: The request fails without creating material or a feature.
    """
    output, command = native_case(f"pipe_invalid_wall_{wall}")
    query = native_query
    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "length_mm", 20)
        guide, line = _path(backend, query)
        before = query(
            backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
        )
        with pytest.raises(ForgeError):
            query(
                backend,
                "solid.pipe",
                {
                    "path_sketch": guide,
                    "path": [line],
                    "diameter": 10,
                    "wall": wall,
                    "operation": "new",
                },
            )
        after = query(
            backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
        )
        assert after["timeline"] == before["timeline"]
        assert after["bodies"] == before["bodies"]
        assert after["params"] == before["params"]
        assert backend.measure() == ()
        _check_path(backend, query, guide, line, 20)


@pytest.mark.parametrize("kind", ["sweep", "pipe", "hollow_pipe"])
@pytest.mark.parametrize("lead", [0, 20])
def test_quarter_arc_path_replay(
    kind, lead, native_case, native_session, native_query
):
    """Given: A quarter-circle path with optional tangent straight lead.
    When: Sweep or pipe the exact original arc and edit its section size.
    Then: The curved solid retains its analytic volume, bore and path identity.
    """
    output, command = native_case(f"quarter_arc_{kind}_{lead}")
    design = output / "model.sc"
    query = native_query
    radius = 30
    midpoint = (radius - radius / math.sqrt(2), -radius / math.sqrt(2))

    def check(backend, size, wall):
        definition = _definition(backend, query, result)
        assert definition["path_sketch"] == guide
        assert definition["path"] == path_curves
        row = query(backend, "sketch.inspect", {"sketch": guide})
        observed = {curve["id"]: curve for curve in row["curves"]}
        assert set(observed) == set(path_curves)
        assert observed[arc]["radius"] == pytest.approx(radius)
        if lead:
            assert observed[line]["start_at"] == pytest.approx((0, 0))
            assert observed[line]["end_at"] == pytest.approx((0, -lead))
        outer = size if kind == "sweep" else size / 2
        inner = outer - wall if kind == "hollow_pipe" else 0
        volume = math.pi * (outer**2 - inner**2) * (lead + math.pi * radius / 2)
        _body(
            backend,
            volume,
            (-outer, -outer, 0),
            (radius, outer, lead + radius + outer),
        )
        classes = query(
            backend,
            "inspect.classify_points",
            {"body": "Result", "points": [[midpoint[0], 0, lead - midpoint[1]]]},
        )["results"]
        assert classes[0]["class"] == ("outside" if kind == "hollow_pipe" else "inside")
        if kind == "sweep":
            assert definition["sketch"] == profile
            section = query(backend, "sketch.inspect", {"sketch": profile})
            assert section["curves"][0]["id"] == circle

    with native_session(output, command, role="build") as backend:
        size = 2 if kind == "sweep" else 4
        _parameter(backend, query, "size_mm", size)
        options = {}
        if kind == "sweep":
            profile = _sketch(backend, query, "XY", "Section")
            (circle,) = query(
                backend, "sketch.circle.center", {"center": [0, 0], "radius": 2}
            )["curves"]
            query(
                backend,
                "sketch.constraint.fix",
                {"entities": [f"{circle}.center"], "fixed": True},
            )
            _dimension(backend, query, [circle], "radius", "size_mm")
            query(backend, "sketch.finish", {})
            options["sketch"] = profile
        else:
            options["diameter"] = "size_mm"
            if kind == "hollow_pipe":
                _parameter(backend, query, "wall_mm", 0.5)
                options["wall"] = "wall_mm"
        guide = _sketch(backend, query, "XZ", "Guide")
        if lead:
            (line,) = query(
                backend,
                "sketch.line",
                {"points": [[0, 0], [0, -lead]], "infer": True},
            )["curves"]
            (arc,) = query(
                backend,
                "sketch.arc.tangent",
                {
                    "start": f"{line}.end",
                    "curve": line,
                    "end": [radius, -lead - radius],
                },
            )["curves"]
            path_curves = [line, arc]
        else:
            (arc,) = query(
                backend,
                "sketch.arc.three_point",
                {
                    "start": [0, 0],
                    "through": list(midpoint),
                    "end": [radius, -radius],
                    "connect": False,
                },
            )["curves"]
            path_curves = [arc]
        query(backend, "sketch.finish", {})
        result = query(
            backend,
            "solid.sweep" if kind == "sweep" else "solid.pipe",
            {
                "path_sketch": guide,
                "path": path_curves,
                "operation": "new",
                "name": "Result",
                "body_name": "Result",
                **options,
            },
        )["feature"]
        check(backend, size, 0.5)
        backend.save(design)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(design)})
        check(backend, size, 0.5)
        changed = 3 if kind == "sweep" else 6
        _edit(backend, query, "size_mm", changed)
        check(backend, changed, 0.5)
        if kind == "hollow_pipe":
            _edit(backend, query, "wall_mm", 1)
        wall = 1 if kind == "hollow_pipe" else 0.5
        check(backend, changed, wall)
        backend.save(design)
        query(backend, "doc.open", {"path": str(design)})
        check(backend, changed, wall)


@pytest.mark.parametrize("section_kind", ["custom", "builtin"])
@pytest.mark.parametrize("pair", ["height_pitch", "height_turns"])
def test_coil_height_quantity_pairs(
    section_kind, pair, native_case, native_session, native_query
):
    """Given: A built-in or radial-axial custom section with two helix quantities.
    When: Edit height and pitch or turns independently, then cold reopen.
    Then: The derived third quantity changes the actual axial reach and volume.
    """
    output, command = native_case(f"coil_{section_kind}_{pair}")
    design = output / "model.sc"
    query = native_query

    def check(backend, height, other):
        definition = _definition(backend, query, result)
        turns = height / other if pair == "height_pitch" else other
        area, centroid, reach = (
            (1, 10.5, 0.5) if section_kind == "custom" else (math.pi, 20, 1)
        )
        (body,) = backend.measure()
        assert body.name == "Result" and body.closed
        assert body.volume_mm3 == pytest.approx(
            2 * math.pi * turns * area * centroid, rel=1e-3
        )
        assert body.minimum[2] == pytest.approx(-reach, abs=1e-5)
        assert body.maximum[2] == pytest.approx(height + reach, abs=1e-5)
        if section_kind == "custom":
            assert definition["sketch"] == section
            row = query(backend, "sketch.inspect", {"sketch": section})
            assert [item["id"] for item in row["curves"]] == curves

    with native_session(output, command, role="build") as backend:
        _parameter(backend, query, "height_mm", 24)
        if pair == "height_pitch":
            key, initial, changed = "pitch_mm", 8, 10
            _parameter(backend, query, key, initial)
            options = {"pitch": key}
        else:
            key, initial, changed = "turns_count", 3, 2.5
            _parameter(backend, query, key, initial, "")
            options = {"revolutions": key}
        if section_kind == "custom":
            section = _sketch(backend, query, "YZ", "Section")
            curves = query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [10, -0.5], "p1": [11, 0.5]},
            )["curves"]
            query(backend, "sketch.finish", {})
            options["sketch"] = section
        else:
            options.update(diameter=40, section_size=2)
        result = query(
            backend,
            "solid.coil",
            {
                "height": "height_mm",
                "operation": "new",
                "name": "Result",
                "body_name": "Result",
                **options,
            },
        )["feature"]
        check(backend, 24, initial)
        backend.save(design)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(design)})
        check(backend, 24, initial)
        for parameter, value, height, other in (
            ("height_mm", 30, 30, initial),
            (key, changed, 30, changed),
            ("height_mm", 24, 24, changed),
            (key, initial, 24, initial),
        ):
            _edit(backend, query, parameter, value)
            check(backend, height, other)
            backend.save(design)
            query(backend, "doc.open", {"path": str(design)})
            check(backend, height, other)

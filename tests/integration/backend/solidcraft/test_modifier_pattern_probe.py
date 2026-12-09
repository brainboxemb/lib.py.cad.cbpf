"""Research probe for repeating a circular bore and its top chamfer."""

import json
import math
import time

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces


@pytest.mark.parametrize("kind", ["hole-and-chamfer", "chamfer-only"])
def test_modifier_pattern_probe(kind, native_case, native_session, native_query):
    """Given: One circular through hole or an existing four-hole grid.
    When: Repeat the hole and its bevel, or only the bevel, then edit saved inputs.
    Then: One closed plate has the exact four beveled bores and independent volume.
    """
    output, command = native_case(f"modifier_pattern_{kind}")
    values = {
        "thickness_mm": 8,
        "diameter_mm": 6,
        "chamfer_mm": 0.5,
        "pitch_x_mm": 40,
        "pitch_y_mm": 30,
    }
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        for name, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": "mm"},
            )
        native_query(
            backend,
            "solid.box",
            {
                "corner": [-40, -30, 0],
                "length": 80,
                "width": 60,
                "height": "thickness_mm",
                "body_name": "Plate",
            },
        )
        hole = native_query(
            backend,
            "solid.hole",
            {
                "targets": ["Plate"],
                "position": [-20, -15, "thickness_mm"],
                "direction": [0, 0, -1],
                "diameter": "diameter_mm",
                "name": "Bore",
            },
        )
        bore = _observed_name(backend, native_query, hole)
        if kind == "chamfer-only":
            _pattern(backend, native_query, [bore], "HoleGrid")
            _verify(backend, native_query, values, holes=4, chamfers=0)
        else:
            _verify(backend, native_query, values, holes=1, chamfers=0)
        seed = _seed_edge(backend, native_query)
        modifier = native_query(
            backend,
            "solid.chamfer",
            {
                "body": "Plate",
                "edges": [{"body": "Plate", "index": seed}],
                "distance": "chamfer_mm",
                "name": "BoreChamfer",
                "tangent_chain": False,
            },
        )
        chamfer = _observed_name(backend, native_query, modifier)
        _verify(
            backend,
            native_query,
            values,
            holes=4 if kind == "chamfer-only" else 1,
            chamfers=1,
        )
        backend.save(output / "before-pattern.sc")
        features = [bore, chamfer] if kind == "hole-and-chamfer" else [chamfer]
        started = time.monotonic()
        result = _pattern(backend, native_query, features, "ChamferedGrid")
        elapsed = time.monotonic() - started
        observed = _observed_name(backend, native_query, result)
        (output / "pattern.json").write_text(
            json.dumps(
                {"features": features, "pattern": observed, "seconds": elapsed},
                indent=2,
            )
        )
        _verify(backend, native_query, values)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(backend, native_query, values)
        for name, value in (
            ("pitch_x_mm", 36),
            ("pitch_y_mm", 27),
            ("diameter_mm", 7),
            ("thickness_mm", 10),
            ("chamfer_mm", 0.7),
            ("chamfer_mm", 0.5),
            ("thickness_mm", 8),
            ("diameter_mm", 6),
            ("pitch_y_mm", 30),
            ("pitch_x_mm", 40),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify(backend, native_query, values)
        backend.save(output / "restored.sc")


def _observed_name(backend, query, result):
    identity = result["feature"]
    assert type(identity) is int and identity >= 0
    name = query(backend, "timeline.inspect", {"feature": identity})["name"]
    assert isinstance(name, str) and name
    return name


def _pattern(backend, query, features, name):
    return query(
        backend,
        "solid.pattern.rectangular",
        {
            "features": features,
            "dir1": [1, 0, 0],
            "dir2": [0, 1, 0],
            "count1": 2,
            "count2": 2,
            "spacing1": "pitch_x_mm",
            "spacing2": "pitch_y_mm",
            "name": name,
        },
    )


def _seed_edge(backend, query):
    faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
    (top,) = [
        f["name"]
        for f in faces
        if f.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
    ]
    (bore,) = [
        f["name"]
        for f in faces
        if f.get("cylinder")
        and f["cylinder"]["origin"][:2] == pytest.approx([-20, -15])
    ]
    edges = query(backend, "model.edges", {"body": "Plate"})["edges"]
    names = {f["name"] for f in faces}
    (edge,) = [e for e in edges if adjacent_faces(e["name"], names) == {top, bore}]
    return edge["index"]


def _verify(backend, query, values, *, holes=4, chamfers=4):
    thickness = values["thickness_mm"]
    radius = values["diameter_mm"] / 2
    distance = values["chamfer_mm"]
    px, py = values["pitch_x_mm"], values["pitch_y_mm"]
    (body,) = backend.measure()
    assert body.name == "Plate" and body.closed
    assert body.minimum == pytest.approx((-40, -30, 0), abs=1e-6)
    assert body.maximum == pytest.approx((40, 30, thickness), abs=1e-6)
    expected = (
        80 * 60 * thickness
        - holes * math.pi * radius**2 * thickness
        - chamfers * math.pi * distance**2 * (radius + distance / 3)
    )
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
    faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
    centers = {
        tuple(round(v, 6) for v in f["cylinder"]["origin"][:2])
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(radius)
    }
    stations = (
        {(-20, -15)}
        if holes == 1
        else {(-20 + i * px, -15 + j * py) for i in range(2) for j in range(2)}
    )
    assert centers == stations
    cones = [f for f in faces if f.get("cone")]
    assert len(cones) == chamfers
    conical_centers = {tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones}
    expected_chamfers = (
        stations if holes == chamfers else ({(-20, -15)} if chamfers == 1 else set())
    )
    assert conical_centers == expected_chamfers
    edges = query(backend, "model.edges", {"body": "Plate"})["edges"]
    names = {f["name"] for f in faces}
    for normal, count, circumference in (
        ([0, 0, -1], holes, 2 * math.pi * radius),
        ([0, 0, 1], chamfers, 2 * math.pi * (radius + distance)),
    ):
        (cap,) = [
            f["name"]
            for f in faces
            if f.get("plane_normal") == pytest.approx(normal, abs=1e-9)
        ]
        circular = {
            f["name"]
            for f in faces
            if (f.get("cylinder") if normal[2] == -1 else f.get("cone"))
        }
        rim = [
            e
            for e in edges
            if (pair := adjacent_faces(e["name"], names))
            and cap in pair
            and pair & circular
        ]
        assert len(rim) == count
        assert [e["length"] for e in rim] == pytest.approx([circumference] * count)

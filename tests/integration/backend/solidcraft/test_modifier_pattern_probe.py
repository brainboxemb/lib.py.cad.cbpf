"""Research probe for repeating a circular bore and its top chamfer or fillet."""

import json
import math
import time

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.parametrize("combined", [True, False])
def test_modifier_pattern_probe(
    modifier, combined, native_case, native_session, native_query
):
    """Given: One circular through hole or an existing four-hole grid.
    When: Repeat the hole and its edge modifier, or only the modifier, then edit saved inputs.
    Then: One closed plate has the exact four modified bores and independent volume.
    """
    kind = "combined" if combined else "modifier_only"
    output, command = native_case(f"{modifier}_pattern_{kind}")
    values = {
        "thickness_mm": 8,
        "diameter_mm": 6,
        "modifier_mm": 0.5,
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
        if not combined:
            _pattern(backend, native_query, [bore], "HoleGrid")
            _verify(backend, native_query, values, modifier, holes=4, modified=0)
        else:
            _verify(backend, native_query, values, modifier, holes=1, modified=0)
        seed = _seed_edge(backend, native_query)
        operation = native_query(
            backend,
            f"solid.{modifier}",
            {
                "body": "Plate",
                "edges": [{"body": "Plate", "index": seed}],
                ("distance" if modifier == "chamfer" else "radius"): "modifier_mm",
                "name": "BoreModifier",
                "tangent_chain": False,
            },
        )
        modified = _observed_name(backend, native_query, operation)
        _verify(
            backend,
            native_query,
            values,
            modifier,
            holes=1 if combined else 4,
            modified=1,
        )
        backend.save(output / "before-pattern.sc")
        features = [bore, modified] if combined else [modified]
        started = time.monotonic()
        result = _pattern(backend, native_query, features, "ModifiedGrid")
        elapsed = time.monotonic() - started
        observed = _observed_name(backend, native_query, result)
        (output / "pattern.json").write_text(
            json.dumps(
                {"features": features, "pattern": observed, "seconds": elapsed},
                indent=2,
            )
        )
        _verify(backend, native_query, values, modifier)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(backend, native_query, values, modifier)
        for name, value in (
            ("pitch_x_mm", 36),
            ("pitch_y_mm", 27),
            ("diameter_mm", 7),
            ("thickness_mm", 10),
            ("modifier_mm", 0.7),
            ("modifier_mm", 0.5),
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
            _verify(backend, native_query, values, modifier)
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


def _verify(backend, query, values, modifier, *, holes=4, modified=4):
    thickness = values["thickness_mm"]
    radius = values["diameter_mm"] / 2
    distance = values["modifier_mm"]
    px, py = values["pitch_x_mm"], values["pitch_y_mm"]
    (body,) = backend.measure()
    assert body.name == "Plate" and body.closed
    assert body.minimum == pytest.approx((-40, -30, 0), abs=1e-6)
    assert body.maximum == pytest.approx((40, 30, thickness), abs=1e-6)
    if modifier == "chamfer":
        removal = math.pi * distance**2 * (radius + distance / 3)
    else:
        # Revolve the square-minus-quarter-circle cross section. Its area
        # and radial first moment give the volume by Pappus's theorem.
        area = distance**2 * (1 - math.pi / 4)
        moment = distance**3 * (5 / 6 - math.pi / 4)
        removal = 2 * math.pi * (radius * area + moment)
    expected = (
        80 * 60 * thickness
        - holes * math.pi * radius**2 * thickness
        - modified * removal
    )
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
    faces = query(backend, "model.faces", {"body": "Plate"})["faces"]
    bores = {
        f["name"]: tuple(round(v, 6) for v in f["cylinder"]["origin"][:2])
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(radius)
    }
    stations = (
        {(-20, -15)}
        if holes == 1
        else {(-20 + i * px, -15 + j * py) for i in range(2) for j in range(2)}
    )
    assert len(bores) == holes and set(bores.values()) == stations
    modified_stations = (
        stations if holes == modified else ({(-20, -15)} if modified == 1 else set())
    )
    for f in faces:
        if f["name"] in bores:
            height = thickness - (
                distance if bores[f["name"]] in modified_stations else 0
            )
            assert f["area"] == pytest.approx(2 * math.pi * radius * height)
    if modifier == "chamfer":
        cones = [f for f in faces if f.get("cone")]
        assert len(cones) == modified
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == modified_stations
    edges = query(backend, "model.edges", {"body": "Plate"})["edges"]
    names = {f["name"] for f in faces}
    rings = [(adjacent_faces(e["name"], names), e["length"]) for e in edges]
    (top,) = [
        f["name"]
        for f in faces
        if f.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
    ]
    (bottom,) = [
        f["name"]
        for f in faces
        if f.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
    ]
    for bore, center in bores.items():
        (lower,) = [length for pair, length in rings if pair == {bore, bottom}]
        assert lower == pytest.approx(2 * math.pi * radius)
        if center in modified_stations:
            # Associate each larger top ring with its original bore through
            # the intervening chamfer/fillet face, not a guessed face label.
            (blend,) = [
                next(iter(pair - {bore}))
                for pair, length in rings
                if pair
                and len(pair) == 2
                and bore in pair
                and bottom not in pair
                and length == pytest.approx(2 * math.pi * radius)
            ]
            assert blend not in {top, bottom} and blend not in bores
            (upper,) = [length for pair, length in rings if pair == {blend, top}]
            assert upper == pytest.approx(2 * math.pi * (radius + distance))
        else:
            (upper,) = [length for pair, length in rings if pair == {bore, top}]
            assert upper == pytest.approx(2 * math.pi * radius)

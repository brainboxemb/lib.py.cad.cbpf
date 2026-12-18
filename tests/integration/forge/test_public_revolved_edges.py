"""Public semantic circular edge selection and saved geometry replay."""

import math

import pytest

from cbpf import (
    Axis,
    Cylinder,
    Close,
    Edges,
    Hole,
    LineTo,
    Parameter,
    Path2D,
    Polygon2D,
    Sketch,
    Start,
    Vector,
    feature,
)
from cbpf.ir import ModelIR


@pytest.mark.parametrize(
    "selection", ["between", "vertex", "start", "end", "rigid", "cut-pattern"]
)
@pytest.mark.verifies("VER-REVOLVE-NAMED-RINGS", id="TEST-REVOLVE-NAMED-RINGS")
def test_revolved_named_rims(selection, native_case, native_session, native_query):
    """Given: A stepped annular revolution with optional cuts and repeated modifiers.
    When: Fillet the shoulder and chamfer the outer end by authored names.
    Then: Independent analytic volumes and both lower rings persist.
    """
    output, command = native_case(f"revolved_named_{selection}")
    path = output / "model.sc"
    query = native_query
    stem = Parameter("stem_mm", 5)
    bore = Parameter("bore_mm", 2)
    shoulder = Parameter("shoulder_mm", 10)
    fillet = Parameter("fillet_mm", 0.5)
    chamfer = Parameter("chamfer_mm", 1)
    with Sketch("Radial") as profile:
        Path2D(
            [
                Start(0, bore, name="inner_bottom"),
                LineTo(0, stem, name="bottom"),
                LineTo(shoulder, stem, name="stem"),
                LineTo(shoulder, 9, name="shoulder"),
                LineTo(20, 9, name="head"),
                LineTo(20, bore, name="top"),
                Close(name="bore"),
            ]
        )
    body = profile.revolve(axis=Axis.X, name="Turned")
    patterned = selection in ("vertex", "cut-pattern")
    repeated_modifier = selection == "cut-pattern"
    if selection == "vertex":
        with feature("grip") as grip:
            body = body + Hole(d=2, depth=3, direction=Vector(-1, 0, 0)).at(20, 7, 0)
        body = body.circular_pattern(feature=grip, count=3, axis=Axis.X)
    if repeated_modifier:
        cutter = Cylinder(d=2, h=4, axis=Axis.X).move(x=19, y=7)
        body = (body - cutter).circular_pattern(source=cutter, count=3, axis=Axis.X)
        rim = body.chamfer(0.2, edges=[(20, 8, 0)], name="PortRim")
        body = rim.circular_pattern(source=rim, count=3, axis=Axis.X)
    rigid = selection == "rigid"
    if rigid:
        body = body.rotate(z=90).move(x=3, y=7, z=11)
    outer = {
        "rigid": Edges.between("bottom", "stem"),
        "between": Edges.between("bottom", "stem"),
        "cut-pattern": Edges.between("bottom", "stem"),
        "vertex": Edges.from_vertices(body.vertices[body.vertices.names[1]]),
        "start": Edges.at_start("stem"),
        "end": Edges.at_end("bottom"),
    }[selection]
    body = body.fillet(fillet, edges=Edges.between("stem", "shoulder"))
    model = body.chamfer(chamfer, edges=outer)

    def check(backend, stem_r, bore_r, station, rounding, bevel):
        (measured,) = backend.measure()
        added = (
            2
            * math.pi
            * (
                stem_r * rounding**2 * (1 - math.pi / 4)
                + rounding**3 * (5 / 6 - math.pi / 4)
            )
        )
        expected = (
            math.pi
            * (
                (stem_r**2 - bore_r**2) * station
                + (81 - bore_r**2) * (20 - station)
                - (stem_r * bevel**2 - bevel**3 / 3)
                - (9 if patterned else 0)
                - (3 * (0.2**2 + 0.2**3 / 3) if repeated_modifier else 0)
            )
            + added
        )
        assert measured.name == "Turned" and measured.closed
        assert measured.volume_mm3 == pytest.approx(expected, abs=1e-4)
        minimum = (-6, 7, 2) if rigid else (0, -9, -9)
        maximum = (12, 27, 20) if rigid else (20, 9, 9)
        assert measured.minimum == pytest.approx(minimum, abs=1e-6)
        assert measured.maximum == pytest.approx(maximum, abs=1e-6)

        def at_ring(point, radius):
            if rigid:
                return point[1] == pytest.approx(7, abs=1e-6) and math.hypot(
                    point[0] - 3, point[2] - 11
                ) == pytest.approx(radius, abs=1e-6)
            return point[0] == pytest.approx(0, abs=1e-6) and math.hypot(
                point[1], point[2]
            ) == pytest.approx(radius, abs=1e-6)

        edges = query(backend, "model.edges", {"body": "Turned"})["edges"]
        rings = []
        for radius in (bore_r, stem_r - bevel):
            matches = [
                edge
                for edge in edges
                if edge["length"] == pytest.approx(2 * math.pi * radius, abs=1e-5)
                and all(
                    at_ring(p, radius)
                    for p in (edge["start"], edge["end"], edge["mid"])
                )
            ]
            assert len(matches) == 1
            rings.append(matches[0]["name"])
        assert rings[0] != rings[1]
        return tuple(rings)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((model.to_ir(),)))
        ring_names = check(backend, 5, 2, 10, 0.5, 1)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert check(backend, 5, 2, 10, 0.5, 1) == ring_names
        for key, value, expected in (
            ("stem_mm", 6, (6, 2, 10, 0.5, 1)),
            ("bore_mm", 2.5, (6, 2.5, 10, 0.5, 1)),
            ("shoulder_mm", 12, (6, 2.5, 12, 0.5, 1)),
            ("fillet_mm", 0.8, (6, 2.5, 12, 0.8, 1)),
            ("chamfer_mm", 1.5, (6, 2.5, 12, 0.8, 1.5)),
        ):
            edit = query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            assert check(backend, *expected) == ring_names
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert check(backend, *expected) == ring_names


@pytest.mark.verifies("VER-SHAPE-PROFILE-REPLAY", id="TEST-LINEAR-NAMED-RECEIVER")
def test_extruded_named_edge_after_pattern(native_case, native_session, native_query):
    """Given: A named rectangular extrusion and an applied blind-hole repeat.
    When: Chamfer the original vertical edge and edit the saved dimensions.
    Then: The common history resolves the edge and analytic volume agrees.
    """
    output, command = native_case("extruded_named_receiver")
    path = output / "model.sc"
    height = Parameter("height_mm", 10)
    bevel = Parameter("bevel_mm", 1)
    diameter = Parameter("bore_mm", 2)
    with Sketch("Plate") as profile:
        Polygon2D([("a", (0, 0)), ("b", (40, 0)), ("c", (40, 30)), ("d", (0, 30))])
    body = profile.extrude(height, name="Plate")
    with feature("drill") as drill:
        body = body + Hole(d=diameter, depth=3, direction=Vector(0, 0, -1)).at(
            10, 10, height
        )
    body = body.linear_pattern(feature=drill, count=3, spacing=10)
    model = body.chamfer(bevel, edges=Edges.from_vertices(body.vertices["a"]))

    def check(backend, h, c, d):
        (measured,) = backend.measure()
        expected = 40 * 30 * h - c**2 * h / 2 - 9 * math.pi * (d / 2) ** 2
        assert measured.closed
        assert measured.volume_mm3 == pytest.approx(expected, abs=1e-4)
        assert measured.minimum == pytest.approx((0, 0, 0), abs=1e-6)
        assert measured.maximum == pytest.approx((40, 30, h), abs=1e-6)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((model.to_ir(),)))
        check(backend, 10, 1, 2)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        for key, value, expected in (
            ("height_mm", 12, (12, 1, 2)),
            ("bevel_mm", 1.5, (12, 1.5, 2)),
            ("bore_mm", 3, (12, 1.5, 3)),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(backend, *expected)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            check(backend, *expected)

"""Public semantic circular edge selection and saved geometry replay."""

import math

import pytest

from cbpf import (
    Axis,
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


@pytest.mark.parametrize("selection", ["between", "vertex", "start", "end"])
@pytest.mark.verifies("VER-REVOLVE-NAMED-RINGS", id="TEST-REVOLVE-NAMED-RINGS")
def test_revolved_named_rims(selection, native_case, native_session, native_query):
    """Given: A stepped annular revolution and optional applied hole pattern.
    When: Fillet the shoulder and chamfer the outer end by authored names.
    Then: Independent analytic volumes and the unmodified inner rim persist.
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
    patterned = selection == "vertex"
    if patterned:
        with feature("grip") as grip:
            body = body + Hole(d=2, depth=3, direction=Vector(-1, 0, 0)).at(20, 7, 0)
        body = body.circular_pattern(feature=grip, count=3, axis=Axis.X)
    outer = {
        "between": Edges.between("bottom", "stem"),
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
            )
            + added
        )
        assert measured.name == "Turned" and measured.closed
        assert measured.volume_mm3 == pytest.approx(expected, abs=1e-4)
        assert measured.minimum == pytest.approx((0, -9, -9), abs=1e-6)
        assert measured.maximum == pytest.approx((20, 9, 9), abs=1e-6)
        edges = query(backend, "model.edges", {"body": "Turned"})["edges"]
        inner = [
            edge
            for edge in edges
            if edge["length"] == pytest.approx(2 * math.pi * bore_r, abs=1e-5)
            and all(
                p[0] == pytest.approx(0, abs=1e-6)
                and math.hypot(p[1], p[2]) == pytest.approx(bore_r, abs=1e-6)
                for p in (edge["start"], edge["end"], edge["mid"])
            )
        ]
        assert len(inner) == 1
        return inner[0]["name"]

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((model.to_ir(),)))
        inner_name = check(backend, 5, 2, 10, 0.5, 1)
        backend.save(path)
    with native_session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        assert check(backend, 5, 2, 10, 0.5, 1) == inner_name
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
            assert check(backend, *expected) == inner_name
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert check(backend, *expected) == inner_name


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

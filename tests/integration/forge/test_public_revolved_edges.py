"""Public semantic circular edge selection and saved geometry replay."""

import json
import math

import pytest

from cbpf import (
    ArcTo,
    Axis,
    Circle2D,
    Close,
    Edges,
    Hole,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Polygon2D,
    Right,
    Sketch,
    Start,
    Up,
    Vector,
    cadmath,
    feature,
    num,
)
from cbpf.ir import ModelIR


@pytest.mark.parametrize("selection", ["between", "vertex", "start", "end", "rigid"])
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
    rigid = selection == "rigid"
    if rigid:
        body = body.rotate(z=90).move(x=3, y=7, z=11)
    outer = {
        "rigid": Edges.between("bottom", "stem"),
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
        minimum = (-6, 7, 2) if rigid else (0, -9, -9)
        maximum = (12, 27, 20) if rigid else (20, 9, 9)
        assert measured.minimum == pytest.approx(minimum, abs=1e-6)
        assert measured.maximum == pytest.approx(maximum, abs=1e-6)

        def at_inner_ring(point):
            if rigid:
                return point[1] == pytest.approx(7, abs=1e-6) and math.hypot(
                    point[0] - 3, point[2] - 11
                ) == pytest.approx(bore_r, abs=1e-6)
            return point[0] == pytest.approx(0, abs=1e-6) and math.hypot(
                point[1], point[2]
            ) == pytest.approx(bore_r, abs=1e-6)

        edges = query(backend, "model.edges", {"body": "Turned"})["edges"]
        inner = [
            edge
            for edge in edges
            if edge["length"] == pytest.approx(2 * math.pi * bore_r, abs=1e-5)
            and all(at_inner_ring(p) for p in (edge["start"], edge["end"], edge["mid"]))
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


@pytest.mark.parametrize("luxury", [False, True])
@pytest.mark.verifies("VER-REVOLVE-STAR-KNOB-LOWER", id="TEST-REVOLVE-STAR-KNOB-LOWER")
def test_star_knob_lower_edges(luxury, native_case, native_session, native_query):
    """Given: The catalog Star Knob with six reliefs and both finish variants.
    When: Replace lower picks, rebuild references and replay saved dimensions.
    Then: Verify lower geometry and isolate any unchanged upstream grip failure.
    """
    variant = "luxury" if luxury else "standard"
    output, command = native_case(f"star_knob_named_{variant}")
    path = output / "model.sc"
    query = native_query
    states = (
        (None, None, (28, 35, 10, 180)),
        ("stem_diameter_mm", 30, (30, 35, 10, 180)),
        ("overall_height_mm", 37, (30, 37, 10, 180)),
        ("bore_diameter_mm", 12, (30, 37, 12, 180)),
    )
    if not luxury:
        states += (
            ("drill_tip_deg", 118, (30, 37, 12, 118)),
            ("drill_tip_deg", 180, (30, 37, 12, 180)),
        )

    def check(backend, values, expected):
        (body,) = backend.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(expected.volume_mm3, abs=1e-4)
        assert body.minimum == pytest.approx(expected.minimum, abs=1e-6)
        assert body.maximum == pytest.approx(expected.maximum, abs=1e-6)
        edges = query(backend, "model.edges", {"body": body.name})["edges"]
        radii = (values[0] / 2 - 1, values[2] / 2)
        names = []
        for radius in radii:
            matches = [
                edge
                for edge in edges
                if edge["length"] == pytest.approx(2 * math.pi * radius, abs=1e-5)
                and all(
                    p[2] == pytest.approx(0, abs=1e-6)
                    and math.hypot(p[0], p[1]) == pytest.approx(radius, abs=1e-6)
                    for p in (edge["start"], edge["end"], edge["mid"])
                )
            ]
            assert len(matches) == 1
            names.append(matches[0]["name"])
        return tuple(names)

    references = []
    for index, (key, value, values) in enumerate(states):
        if not luxury and key == "drill_tip_deg" and value == 180:
            # The final edit restores the earlier flat-bore input exactly.
            assert values == states[-3][2]
            references.append(references[-2])
            continue
        ref_output, ref_command = native_case(f"star_knob_{variant}_reference_{index}")
        with native_session(ref_output, ref_command, role="build") as backend:
            backend.execute(ModelIR((_star_knob(values, luxury, False).to_ir(),)))
            (body,) = backend.measure()
            references.append(body)
        if luxury:
            # Even a failed saved grip replay must not hide a lower-edge
            # selection regression at any of the independently rebuilt sizes.
            case_output, case_command = native_case(
                f"star_knob_luxury_named_rebuild_{index}"
            )
            with native_session(case_output, case_command, role="build") as backend:
                backend.execute(ModelIR((_star_knob(values, True, True).to_ir(),)))
                check(backend, values, references[-1])
    if not luxury:
        radius = states[-1][2][2] / 2
        cone = math.pi * radius**3 / (3 * math.tan(math.radians(59)))
        assert references[-3].volume_mm3 - references[-2].volume_mm3 == pytest.approx(
            cone, abs=1e-4
        )

    # Reproduce saved-edit behavior with the original coordinate-picked
    # lower modifiers. This separates the pre-existing grip feature from
    # the new semantic lower boundaries; no failed document is saved.
    failed_edit = None
    reference_errors = []
    if luxury:
        ref_output, ref_command = native_case("star_knob_luxury_saved_reference")
        ref_path = ref_output / "model.sc"
        with native_session(ref_output, ref_command, role="build") as backend:
            original = _star_knob(states[0][2], True, False, parameterized=True)
            backend.execute(ModelIR((original.to_ir(),)))
            ref_names = check(backend, states[0][2], references[0])
            backend.save(ref_path)
        with native_session(
            ref_output, ref_command, trace="replay.json", role="verify"
        ) as backend:
            query(backend, "doc.open", {"path": str(ref_path)})
            for index, (key, value, values) in enumerate(states):
                if key is None:
                    assert check(backend, values, references[index]) == ref_names
                    backend.save(ref_path)
                    query(backend, "doc.open", {"path": str(ref_path)})
                    assert check(backend, values, references[index]) == ref_names
                    continue
                edit = query(
                    backend, "parameters.change", {"name": key, "expression": value}
                )
                if edit["errors"]:
                    assert [error["feature"] for error in edit["errors"]] == [
                        "grip_top_fillet"
                    ]
                    assert "no longer exists" in edit["errors"][0]["error"]
                    failed_edit = key
                    reference_errors = edit["errors"]
                    break
                assert check(backend, values, references[index]) == ref_names
                backend.save(ref_path)
                query(backend, "doc.open", {"path": str(ref_path)})
                assert check(backend, values, references[index]) == ref_names

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((_star_knob(states[0][2], luxury, True).to_ir(),)))
        names = check(backend, states[0][2], references[0])
        backend.save(path)
    with native_session(output, command, trace="replay.json", role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        for index, (key, value, values) in enumerate(states):
            if key is not None:
                edit = query(
                    backend, "parameters.change", {"name": key, "expression": value}
                )
                if key == failed_edit:
                    assert edit["errors"] == reference_errors
                    (output / "grip_replay_boundary.json").write_text(
                        json.dumps(
                            {
                                "parameter": key,
                                "value": value,
                                "errors": reference_errors,
                            },
                            indent=2,
                        )
                    )
                    break
                assert edit["errors"] == [], (key, value, failed_edit, reference_errors)
            observed = check(backend, values, references[index])
            if key == "drill_tip_deg":
                # Changing flat/drilled topology may rename the bore wall.
                # The unrelated outer chamfer must retain its exact identity.
                assert observed[0] == names[0]
                names = observed
            assert observed == names
            backend.save(path)
            query(backend, "doc.open", {"path": str(path)})
            assert check(backend, values, references[index]) == names


def _star_knob(values, luxury, semantic, *, parameterized=None):
    """Reproduce catalog d032c3fa geometry; change only the tested inputs."""
    stem_d, height, bore_d, tip = values
    if parameterized is None:
        parameterized = semantic
    if parameterized:
        stem_d = Parameter("stem_diameter_mm", stem_d)
        height = Parameter("overall_height_mm", height)
        bore_d = Parameter("bore_diameter_mm", bore_d)
        tip = Parameter("drill_tip_deg", tip)
    head_r = 27
    stem_r = stem_d / 2
    radius = 130
    ratio = head_r / radius
    shoulder = height - 16 - radius * (1 - cadmath.sqrt(1 - ratio * ratio))
    mid_z = height - radius * (1 - cadmath.sqrt(1 - ratio * ratio / 4))
    with Sketch("Outer profile", plane=Plane.XZ) as profile:
        Path2D(
            [
                Start(0, 0),
                Right(stem_r, name="bottom"),
                Up(shoulder, name="stem"),
                Right(head_r - stem_r, name="shoulder"),
                Up(16, name="rim"),
                ArcTo(through=(head_r / 2, mid_z), end=(0, height), name="crown"),
                Close(name="axis"),
            ]
        )
    knob = profile.revolve(axis=Axis.Z, name="Knob")
    with Sketch("Grip relief", plane=Plane.XY) as relief:
        Circle2D(r=17).move(y=39)
    cutter = relief.extrude(40)
    knob = (knob - cutter).circular_pattern(
        source=cutter, count=6, angle=360, axis=Axis.Z
    )
    if luxury:
        y = (head_r**2 + 39**2 - 17**2) / (2 * 39)
        x = math.sqrt(head_r**2 - y**2)
        z = num(shoulder + 8)
        rounded = knob.fillet(2, edges=[(-x, y, z), (x, y, z)], name="grip_side_fillet")
        knob = rounded.circular_pattern(source=rounded, count=6, angle=360, axis=Axis.Z)
        angle = math.radians(60)
        knob = knob.fillet(
            2,
            edges=[
                (head_r * math.cos(angle), head_r * math.sin(angle), num(shoulder + 16))
            ],
            tangent_chain=True,
            name="grip_top_fillet",
        )
    shoulder_edge = (
        Edges.between("stem", "shoulder")
        if semantic
        else [(num(stem_r), 0, num(shoulder))]
    )
    bottom_edge = Edges.between("bottom", "stem") if semantic else [(num(stem_r), 0, 0)]
    knob = knob.fillet(2, edges=shoulder_edge)
    knob = knob.chamfer(1, edges=bottom_edge)
    return knob + Hole(d=bore_d, depth=20, tip_angle_deg=tip).at(0, 0, 0)

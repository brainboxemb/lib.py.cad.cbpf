"""Measure complete logical feature spans independently of the command plan."""

import math

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, EdgeModifierIR, FeatureMirrorIR
from cbpf.ir.sketch import LineSegmentIR, PathIR, PathVertexIR, Rectangle2DIR, SketchIR
from cbpf.shared.geometry import Edges, Plane


def _repeat(seed, mode, refs):
    if mode == "mirror":
        return Shape3DIR(FeatureMirrorIR(seed, Plane.YZ, refs))
    if mode == "rectangular":
        return Shape3DIR(
            BodyPatternIR(
                seed,
                mode,
                (2, 2),
                (20, 20),
                (1, 0, 0),
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
                operation_refs=refs,
            )
        )
    if mode == "circular":
        return Shape3DIR(
            BodyPatternIR(seed, mode, (2,), (), (0, 0, 1), operation_refs=refs)
        )
    guide = None
    if mode == "path":
        # Both seed centers project onto one long forward segment. The
        # implicit path start is the projected source, not the first vertex.
        points = ((0, 15), (60, 15), (60, 45), (0, 45))
        guide = SketchIR(
            "Guide",
            Plane.XY,
            (
                PathIR(
                    tuple(PathVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                    tuple(LineSegmentIR(f"s{i}") for i in range(4)),
                ),
            ),
        )
    return Shape3DIR(
        BodyPatternIR(
            seed, mode, (2,), (20,), (1, 0, 0), path=guide, operation_refs=refs
        )
    )


def _check_features(backend, query, expected_operations):
    commands = [c.to_dict() for c in backend.last_commands]
    repeats = [
        c
        for c in commands
        if c["command"].startswith("solid.pattern.") or c["command"] == "solid.mirror"
    ]
    (repeat,) = repeats
    assert "bodies" not in repeat["params"]
    assert not any(c["command"] in ("solid.combine", "solid.remove") for c in commands)
    actual = [
        c["params"]["operation"] for c in commands if c["command"] == "solid.cylinder"
    ]
    assert actual == expected_operations
    requests = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        in ("solid.cylinder", "solid.chamfer")
    ]
    names = []
    for request in requests:
        (response,) = [
            row["response"]
            for row in backend.trace
            if row.get("response", {}).get("id") == request["id"]
        ]
        identity = backend._payload(response["result"])["feature"]
        names.append(query(backend, "timeline.inspect", {"feature": identity})["name"])
    assert len(names) == 3 and len(set(names)) == 3
    assert repeat["params"]["features"] == names


@pytest.mark.parametrize(
    "mode", ["linear", "rectangular", "circular", "path", "mirror"]
)
@pytest.mark.verifies("VER-SOLPAT-SPAN-GEOMETRY", id="TEST-SOLPAT-SPAN-GEOMETRY")
def test_composite_span_geometry(mode, native_case, native_session, native_query):
    """Given: Two applied cylindrical cutters as one logical operation.
    When: Repeat their span and only the larger bore's chamfer.
    Then: Every pair is complete and only the selected rims are beveled.
    """
    output, command = native_case(f"adapter_span_{mode}")
    values = {"diameter_mm": 6, "chamfer_mm": 0.5, "thickness_mm": 10}
    parameters = {
        name: ParameterIR(name, LiteralIR(value), "mm")
        for name, value in values.items()
    }
    plate = Shape3DIR(BoxIR(120, 100, parameters["thickness_mm"]), name="Plate")
    a = Shape3DIR(CylinderIR(parameters["diameter_mm"], 30), position=(15, 15, 0))
    b = Shape3DIR(CylinderIR(4, 30), position=(25, 15, 0))
    tool = Shape3DIR(BooleanIR(a, b, "join"))
    cut = Shape3DIR(BooleanIR(plate, tool, "cut"))
    bevel = Shape3DIR(
        EdgeModifierIR(
            cut,
            parameters["chamfer_mm"],
            Edges("points", points=((18, 15, 5),)),
            kind="chamfer",
        )
    )
    model = ModelIR((_repeat(bevel, mode, (1, 0)),))
    a_stations = {(15, 15)}
    b_stations = {(25, 15)}
    if mode == "mirror":
        a_stations.add((-15, 15))
        b_stations.add((-25, 15))
    elif mode == "circular":
        a_stations.add((-15, -15))
        b_stations.add((-25, -15))
    elif mode == "rectangular":
        a_stations = {(15 + x, 15 + y) for x in (0, 20) for y in (0, 20)}
        b_stations = {(25 + x, 15 + y) for x in (0, 20) for y in (0, 20)}
    else:
        a_stations.add((35, 15))
        b_stations.add((45, 15))

    def verify(backend):
        thickness = values["thickness_mm"]
        radius = values["diameter_mm"] / 2
        chamfer = values["chamfer_mm"]
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-60, -50, -thickness / 2), abs=1e-6)
        assert body.maximum == pytest.approx((60, 50, thickness / 2), abs=1e-6)
        expected = 120 * 100 * thickness - math.pi * (
            len(a_stations)
            * (radius**2 * thickness + chamfer**2 * (radius + chamfer / 3))
            + len(b_stations) * 4 * thickness
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        for r, stations, height in (
            (radius, a_stations, thickness - chamfer),
            (2, b_stations, thickness),
        ):
            bores = [
                f
                for f in faces
                if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(r)
            ]
            assert len(bores) == len(stations)
            assert {
                tuple(round(v, 6) for v in f["cylinder"]["origin"][:2]) for f in bores
            } == stations
            assert all(
                f["area"] == pytest.approx(2 * math.pi * r * height) for f in bores
            )
        cones = [f for f in faces if f.get("cone")]
        assert len(cones) == len(a_stations)
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == a_stations
        edges = native_query(backend, "model.edges", {"body": "Plate"})["edges"]
        names = {f["name"] for f in faces}
        (bottom,) = [
            f["name"]
            for f in faces
            if f.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
        ]
        for face in faces:
            if face.get("cylinder"):
                r = face["cylinder"]["radius"]
                (rim,) = [
                    e["length"]
                    for e in edges
                    if adjacent_faces(e["name"], names) == {face["name"], bottom}
                ]
                assert rim == pytest.approx(2 * math.pi * r)

    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        assert backend.execute(model).created_bodies == ("Plate",)
        _check_features(backend, native_query, ["cut", "cut"])
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for name, value in (
            ("diameter_mm", 7),
            ("chamfer_mm", 0.7),
            ("thickness_mm", 12),
            ("thickness_mm", 10),
            ("chamfer_mm", 0.5),
            ("diameter_mm", 6),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            verify(backend)


@pytest.mark.parametrize("mode", ["rectangular", "mirror"])
@pytest.mark.verifies(
    "VER-SOLPAT-ADDITIVE-GROUP-GEOMETRY", id="TEST-SOLPAT-ADDITIVE-GROUP-GEOMETRY"
)
def test_dependent_join_cut_span_geometry(
    mode, native_case, native_session, native_query
):
    """Given: A joined cylinder drilled through and chamfered on its upper rim.
    When: Repeat the entire join, cut and modifier.
    Then: Both raised annuli retain the through bore and chamfer on one plate.
    """
    output, command = native_case(f"adapter_additive_span_{mode}")
    values = {"diameter_mm": 4, "chamfer_mm": 0.5}
    parameters = {
        name: ParameterIR(name, LiteralIR(value), "mm")
        for name, value in values.items()
    }
    plate = Shape3DIR(BoxIR(120, 100, 10), name="Plate")
    boss = Shape3DIR(CylinderIR(12, 6), position=(20, 15, 7))
    raised = Shape3DIR(BooleanIR(plate, boss, "join"))
    tool = Shape3DIR(CylinderIR(parameters["diameter_mm"], 30), position=(20, 15, 0))
    cut = Shape3DIR(BooleanIR(raised, tool, "cut"))
    bevel = Shape3DIR(
        EdgeModifierIR(
            cut,
            parameters["chamfer_mm"],
            Edges("points", points=((22, 15, 10),)),
            kind="chamfer",
        )
    )
    root = (
        Shape3DIR(FeatureMirrorIR(bevel, Plane.YZ, (2, 1, 0)))
        if mode == "mirror"
        else Shape3DIR(
            BodyPatternIR(
                bevel,
                "rectangular",
                (2, 1),
                (20, 20),
                (1, 0, 0),
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
                operation_refs=(2, 1, 0),
            )
        )
    )
    stations = {(20, 15), (-20, 15) if mode == "mirror" else (40, 15)}

    def verify(backend):
        r = values["diameter_mm"] / 2
        c = values["chamfer_mm"]
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-60, -50, -5), abs=1e-6)
        assert body.maximum == pytest.approx((60, 50, 10), abs=1e-6)
        assert body.volume_mm3 == pytest.approx(
            120000 + 2 * math.pi * (36 * 5 - r**2 * 15 - c**2 * (r + c / 3)),
            abs=1e-4,
            rel=0,
        )
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        for radius, height in ((r, 15 - c), (6, 5)):
            cylinders = [
                f
                for f in faces
                if f.get("cylinder")
                and f["cylinder"]["radius"] == pytest.approx(radius)
            ]
            assert len(cylinders) == 2
            assert {
                tuple(round(v, 6) for v in f["cylinder"]["origin"][:2])
                for f in cylinders
            } == stations
            assert all(
                f["area"] == pytest.approx(2 * math.pi * radius * height)
                for f in cylinders
            )
        cones = [f for f in faces if f.get("cone")]
        assert len(cones) == 2
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == stations

    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        assert backend.execute(ModelIR((root,))).created_bodies == ("Plate",)
        _check_features(backend, native_query, ["join", "cut"])
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for name, value in (
            ("diameter_mm", 5),
            ("chamfer_mm", 0.7),
            ("chamfer_mm", 0.5),
            ("diameter_mm", 4),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            verify(backend)


@pytest.mark.parametrize("mode", ["rectangular", "mirror"])
@pytest.mark.parametrize("producer", ["box", "extrude"])
@pytest.mark.verifies(
    "VER-SOLPAT-ADDITIVE-GROUP-GEOMETRY", id="TEST-SOLPAT-ADDITIVE-GROUP-GENERIC"
)
def test_dependent_non_cylinder_group_geometry(
    mode, producer, native_case, native_session, native_query
):
    """Given: A rectangular raised post and through bore on a single plate.
    When: Repeat their exact join and cut as a group and edit the bore.
    Then: Retain both posts, independently measured bores and one solid.
    """
    output, command = native_case(f"generic_group_{producer}_{mode}")
    diameter = ParameterIR("diameter_mm", LiteralIR(4), "mm")
    plate = Shape3DIR(BoxIR(120, 100, 10), name="Plate")
    if producer == "box":
        post = Shape3DIR(BoxIR(12, 12, 6), position=(20, 15, 7))
    else:
        sketch = SketchIR(
            "Post", Plane.XY, (Rectangle2DIR(12, 12, (20, 15)),), offset=4
        )
        post = Shape3DIR(ExtrudeIR(sketch, 6))
    joined = Shape3DIR(BooleanIR(plate, post, "join"))
    cutter = Shape3DIR(CylinderIR(diameter, 30), position=(20, 15, 0))
    cut = Shape3DIR(BooleanIR(joined, cutter, "cut"))
    root = (
        Shape3DIR(FeatureMirrorIR(cut, Plane.YZ, (1, 0)))
        if mode == "mirror"
        else Shape3DIR(
            BodyPatternIR(
                cut,
                "rectangular",
                (2, 1),
                (20, 20),
                (1, 0, 0),
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
                operation_refs=(1, 0),
            )
        )
    )
    stations = {(20, 15), (-20, 15) if mode == "mirror" else (40, 15)}

    def verify(backend, d):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            120000 + 2 * (12 * 12 * 5 - math.pi * (d / 2) ** 2 * 15),
            abs=1e-4,
            rel=0,
        )
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        bores = [f for f in faces if f.get("cylinder")]
        assert len(bores) == 2
        assert all(f["cylinder"]["radius"] == pytest.approx(d / 2) for f in bores)
        assert {
            tuple(round(v, 6) for v in f["cylinder"]["origin"][:2]) for f in bores
        } == stations

    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        assert backend.execute(ModelIR((root,))).created_bodies == ("Plate",)
        commands = [c.to_dict() for c in backend.last_commands]
        (repeat,) = [
            c
            for c in commands
            if c["command"].startswith("solid.pattern.")
            or c["command"] == "solid.mirror"
        ]
        assert len(repeat["params"]["features"]) == 2
        assert "bodies" not in repeat["params"]
        assert not any(c["command"] == "solid.combine" for c in commands)
        verify(backend, 4)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 4)
        for d in (5, 4):
            edit = native_query(
                backend, "parameters.change", {"name": "diameter_mm", "expression": d}
            )
            assert edit["errors"] == []
            verify(backend, d)

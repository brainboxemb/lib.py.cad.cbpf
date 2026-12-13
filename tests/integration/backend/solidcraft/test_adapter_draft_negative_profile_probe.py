"""Measure named flank Draft on the consumer's extrusion orientation."""

import json
import math

import pytest

from cbpf.backend.solidcraft.named_edges import (
    observe_named_edges,
    plan_named_edges,
    profile_faces,
)
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, DraftIR, ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, FeatureMirrorIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Edges, Faces, Plane


def test_draft_named_negative_profile(native_case, native_session, native_query):
    """Given: An offset YZ trapezoid extruded in -X and another solid.
    When: Draft named flanks and edit the length, neutral plane and angle.
    Then: The closed volume, flank sections and unselected planes agree,
          including after save/reopen; the other solid is unchanged.
    """
    output, command = native_case("draft_named_negative_profile")
    path = output / "model.sc"
    points = ((-21, 0), (-9, 0), (-12, 6), (-18, 6))
    sketch = SketchIR(
        "Section",
        Plane.YZ,
        (
            ContourIR(
                tuple(ContourVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                tuple(LineSegmentIR(f"s{i}") for i in range(4)),
            ),
        ),
        offset=24,
    )
    length = ParameterIR("length_mm", LiteralIR(20), "mm")
    source = ShapeIR(
        ExtrudeIR(sketch, length, direction=Direction.NEGATIVE), name="Slide"
    )
    other = ShapeIR(BoxIR(5, 5, 5), position=(10, 30, 0), name="Other")
    model = ModelIR((source, other))

    def verify(backend, extent, neutral, angle):
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Slide", "Other"}
        body, other_body = measured["Slide"], measured["Other"]
        assert body.closed and other_body.closed
        assert other_body.volume_mm3 == pytest.approx(125, abs=1e-5)
        assert other_body.minimum == pytest.approx((7.5, 27.5, -2.5))
        assert other_body.maximum == pytest.approx((12.5, 32.5, 2.5))
        factor = math.sqrt(1.25) * math.tan(math.radians(angle))
        volume = extent * 54 - 12 * extent * (neutral - 24 + extent / 2) * factor
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(24 - extent, abs=1e-5)
        assert body.maximum[0] == pytest.approx(24, abs=1e-5)
        assert body.minimum[2] == pytest.approx(0, abs=1e-5)
        assert body.maximum[2] == pytest.approx(6, abs=1e-5)
        stations = [24 - extent * fraction for fraction in (0.1, 0.5, 0.9)]
        if 24 - extent < neutral < 24:
            stations.append(neutral)
        samples = [
            (x, z, sign)
            for x in stations
            for z in (1, 5)
            for sign in (-1, 1)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Slide"],
                "clouds": False,
                "rays": [
                    {"origin": [x, -15 + sign * 20, z], "dir": [0, -sign, 0]}
                    for x, z, sign in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, z, sign) in zip(hits, samples, strict=True):
            half = 6 - 0.5 * z - (neutral - x) * factor
            assert hit["point"] == pytest.approx(
                [x, -15 + sign * half, z], abs=1e-5
            )
        faces = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        assert len(faces) == 6
        for axis, value, sign in (
            (0, 24 - extent, -1),
            (0, 24, 1),
            (2, 0, -1),
            (2, 6, 1),
        ):
            normal = [sign if i == axis else 0 for i in range(3)]
            selected = [
                face for face in faces if face["plane_normal"] == pytest.approx(normal)
            ]
            assert len(selected) == 1
            assert selected[0]["point"][axis] == pytest.approx(value, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        verify(backend, 20, 24, 0)
        picks = _observed_profile_faces(
            backend, native_query, result, source, ("s0", "s1", "s2", "s3"),
            ("s1", "s3"), "Slide",
        )
        for name, expression, unit in (
            ("draft_deg", "-5 deg", "deg"),
            ("neutral_mm", "24 mm", "mm"),
        ):
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": expression, "unit": unit},
            )
        plane = native_query(
            backend,
            "construct.plane.offset",
            {
                "name": "DraftNeutral",
                "base": {
                    "origin": ["neutral_mm", 0, 0],
                    "x_dir": [0, 1, 0],
                    "y_dir": [0, 0, 1],
                },
                "offset": 0,
            },
        )
        result = native_query(
            backend,
            "solid.draft",
            {
                "body": "Slide",
                "faces": picks,
                "angle": "draft_deg",
                "neutral": plane["feature"],
                "pull": [-1, 0, 0],
            },
        )
        assert result["changed_bodies"] == ["Slide"]
        assert result["created_bodies"] == result["removed_bodies"] == []
        verify(backend, 20, 24, -5)
        backend.save(path)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, 20, 24, -5)
        for name, expression, extent, neutral, angle in (
            ("length_mm", "12 mm", 12, 24, -5),
            ("neutral_mm", "20 mm", 12, 20, -5),
            ("draft_deg", "5 deg", 12, 20, 5),
            ("length_mm", "20 mm", 20, 20, 5),
            ("neutral_mm", "24 mm", 20, 24, 5),
            ("draft_deg", "-5 deg", 20, 24, -5),
        ):
            reply = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": expression},
            )
            assert reply["errors"] == []
            verify(backend, extent, neutral, angle)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend, extent, neutral, angle)


def _detached_draft_tool(operation, angle):
    """Build the same closed stock and a cardinal two-sided Draft tool."""
    stock = ShapeIR(BoxIR(44, 60, 12), position=(0, 0, 6), name="Stock")
    blank = ShapeIR(
        BoxIR(20, 8, 6),
        position=(12, -15, 7 if operation == "cut" else 14),
        name="Tool",
    )
    tool = ShapeIR(
        DraftIR(
            blank,
            angle,
            (Faces.FRONT, Faces.BACK),
            ConstructionPlaneIR(Plane.YZ, (2, 0, 0)),
            (1, 0, 0),
        ),
        name="Tool",
    )
    return ShapeIR(BooleanIR(stock, tool, operation), name="Stock")


@pytest.mark.parametrize(
    "operation,repeat", [("cut", False), ("join", False), ("cut", True)]
)
def test_draft_detached_composition(
    operation, repeat, native_case, native_session, native_query
):
    """Given: A stock and a detached, cardinal two-sided Draft tool.
    When: Apply the tool using CBPF neutral intent; repeat the cut if requested.
    Then: The exact consuming Combine and measured sections remain editable.
    """
    output, command = native_case(f"draft_detached_{operation}_{repeat}")
    path = output / "model.sc"
    angle = ParameterIR("draft_deg", LiteralIR(3), "deg")
    combined = _detached_draft_tool(operation, angle)
    count = ParameterIR("repeat_count", LiteralIR(3), "")
    root = (
        ShapeIR(
            BodyPatternIR(
                combined, "linear", (count,), (15,), (0, 1, 0), source_step=0
            ),
            name="Stock",
        )
        if repeat
        else combined
    )

    def verify(backend, angle, stations):
        (body,) = backend.measure()
        assert body.name == "Stock" and body.closed
        cut = operation == "cut"
        factor = math.tan(math.radians(angle))
        volume = 20 * (6 if cut else 5) * (8 - 20 * factor)
        expected = 44 * 60 * 12 + (-1 if cut else 1) * stations * volume
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        samples = [
            (x, -15 + station * 15, sign)
            for x in (4, 12, 20)
            for station in range(stations)
            for sign in (-1, 1)
        ]
        z = 7 if cut else 14
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Stock"],
                "clouds": False,
                "rays": [
                    {
                        "origin": [x, y if cut else y + sign * 7, z],
                        "dir": [0, sign if cut else -sign, 0],
                    }
                    for x, y, sign in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, y, sign) in zip(hits, samples, strict=True):
            half = 4 - (x - 2) * factor
            assert hit["point"] == pytest.approx([x, y + sign * half, z], abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((root,)))
        commands = [item.to_dict() for item in backend.last_commands]
        (combine,) = [row for row in commands if row["command"] == "solid.combine"]
        assert combine["params"]["operation"] == operation
        assert combine["params"]["target"] == "Stock"
        (draft,) = [row for row in commands if row["command"] == "solid.draft"]
        assert draft["params"]["body"] == "Tool"
        if repeat:
            (request,) = [
                event["request"]
                for event in backend.trace
                if event.get("request", {})
                .get("params", {})
                .get("arguments", {})
                .get("command")
                == "solid.combine"
            ]
            (reply,) = [
                event["response"]
                for event in backend.trace
                if event.get("response", {}).get("id") == request["id"]
            ]
            applied = json.loads(reply["result"]["content"][0]["text"])
            (pattern,) = [
                row for row in commands if row["command"] == "solid.pattern.rectangular"
            ]
            assert pattern["params"]["features"] == [applied["name"]]
        verify(backend, 3, 3 if repeat else 1)
        backend.save(path)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        stations = 3 if repeat else 1
        verify(backend, 3, stations)
        edits = [("draft_deg", "-3 deg", -3, stations)]
        if repeat:
            edits.extend(
                [
                    ("repeat_count", 2, -3, 2),
                    ("repeat_count", 3, -3, 3),
                ]
            )
        edits.append(("draft_deg", "3 deg", 3, stations))
        for name, expression, angle, stations in edits:
            result = native_query(
                backend, "parameters.change", {"name": name, "expression": expression}
            )
            assert result["errors"] == []
            verify(backend, angle, stations)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend, angle, stations)


def test_draft_detached_composition_limits():
    """Given: A detached drafted additive tool and a patterned drafted cut.
    When: Plan the additive repeat or the cut and repeat mirror group.
    Then: The current explicit applied-source guards refuse both plans.
    """
    joined = _detached_draft_tool("join", 3)
    additive = ShapeIR(
        BodyPatternIR(joined, "linear", (3,), (15,), (0, 1, 0), operation_ref=0)
    )
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate(ModelIR((additive,)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert "applied pattern source" in str(caught.value)

    cut = _detached_draft_tool("cut", 3)
    patterned = ShapeIR(
        BodyPatternIR(cut, "linear", (3,), (15,), (0, 1, 0), source_step=0)
    )
    mirrored = ShapeIR(FeatureMirrorIR(patterned, Plane.YZ, (0, 1)))
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate(ModelIR((mirrored,)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert "Feature mirror" in str(caught.value)


@pytest.mark.parametrize("include_neck", [False, True])
def test_draft_male_key_shoulder(
    include_neck, native_case, native_session, native_query
):
    """Given: A six-sided key with distinct inclined flanks and vertical neck.
    When: Draft the two inclined faces or also draft both neck faces.
    Then: The independently predicted shoulder and section geometry agree.
    """
    output, command = native_case(f"draft_key_neck_{include_neck}")
    path = output / "model.sc"
    points = ((-5, 0), (5, 0), (3, 4), (3, 6), (-3, 6), (-3, 4))
    curve_names = tuple(f"s{i}" for i in range(6))
    sketch = SketchIR(
        "MaleKey",
        Plane.YZ,
        (
            ContourIR(
                tuple(ContourVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                tuple(LineSegmentIR(name) for name in curve_names),
            ),
        ),
        offset=24,
    )
    source = ShapeIR(
        ExtrudeIR(sketch, 12, direction=Direction.NEGATIVE), name="Key"
    )
    model = ModelIR((source,))
    selected = ("s1", "s2", "s4", "s5") if include_neck else ("s1", "s5")

    def verify(backend, angle):
        (body,) = backend.measure()
        assert body.name == "Key" and body.closed
        length, height, bottom, neck, k = 12, 6, 5, 3, 0.5
        slope = -math.tan(math.radians(angle))
        b = slope * math.sqrt(1 + k**2)
        n = slope if include_neck else 0
        delta = bottom - neck
        c = b - n
        volume = (
            2 * height * (neck * length + n * length**2 / 2)
            + (delta**2 * length + delta * c * length**2 + c**2 * length**3 / 3)
            / k
        )
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(12, abs=1e-5)
        assert body.maximum[0] == pytest.approx(24, abs=1e-5)
        assert body.minimum[2] == pytest.approx(0, abs=1e-5)
        assert body.maximum[2] == pytest.approx(6, abs=1e-5)
        samples = []
        for x in (13, 18, 23):
            d = 24 - x
            shoulder = (delta + c * d) / k
            assert 0.2 < shoulder < height - 0.2
            for z in (1, shoulder - 0.2, shoulder + 0.2, 5.8):
                half = max(neck + n * d, bottom + b * d - k * z)
                for sign in (-1, 1):
                    samples.append((x, z, sign, half))
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Key"],
                "clouds": False,
                "rays": [
                    {"origin": [x, sign * 20, z], "dir": [0, -sign, 0]}
                    for x, z, sign, _ in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, z, sign, half) in zip(hits, samples, strict=True):
            assert hit["point"] == pytest.approx([x, sign * half, z], abs=1e-5)
        faces = native_query(backend, "model.faces", {"body": "Key"})["faces"]
        assert len(faces) == 8
        for axis, value, sign in ((0, 12, -1), (0, 24, 1), (2, 0, -1), (2, 6, 1)):
            normal = [sign if i == axis else 0 for i in range(3)]
            planes = [
                face for face in faces if face["plane_normal"] == pytest.approx(normal)
            ]
            assert len(planes) == 1
            assert planes[0]["point"][axis] == pytest.approx(value, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        verify(backend, 0)
        picks = _observed_profile_faces(
            backend, native_query, result, source, curve_names, selected, "Key"
        )
        native_query(
            backend,
            "parameters.add",
            {"name": "draft_deg", "expression": "-3 deg", "unit": "deg"},
        )
        applied = native_query(
            backend,
            "solid.draft",
            {
                "body": "Key",
                "faces": picks,
                "angle": "draft_deg",
                "neutral": {"origin": [24, 0, 0], "normal": [1, 0, 0]},
                "pull": [-1, 0, 0],
            },
        )
        assert applied["changed_bodies"] == ["Key"]
        assert applied["created_bodies"] == applied["removed_bodies"] == []
        verify(backend, -3)
        backend.save(path)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, -3)
        for angle in (3, -3):
            result = native_query(
                backend,
                "parameters.change",
                {"name": "draft_deg", "expression": f"{angle} deg"},
            )
            assert result["errors"] == []
            verify(backend, angle)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend, angle)


def _observed_profile_faces(
    backend, native_query, result, source, curve_names, selected, body
):
    """Reuse actual sketch IDs and exact observed cap adjacency."""
    (request,) = [
        event["request"]
        for event in backend.trace
        if event.get("request", {})
        .get("params", {})
        .get("arguments", {})
        .get("command")
        == "sketch.line"
    ]
    (reply,) = [
        event["response"]
        for event in backend.trace
        if event.get("response", {}).get("id") == request["id"]
    ]
    curve_ids = json.loads(reply["result"]["content"][0]["text"])["curves"]
    bindings = dict(zip(curve_names, curve_ids, strict=True))
    (sketch_id,) = result.created_sketches
    picks_plan = plan_named_edges(
        source,
        Edges.from_profile(*selected),
        (0, 0, 0),
        ExtrudeTranslator().translate,
    )
    faces = native_query(backend, "model.faces", {"body": body})["faces"]
    observed = observe_named_edges(
        picks_plan,
        bindings,
        native_query(backend, "sketch.inspect", {"sketch": sketch_id}),
        native_query(backend, "model.edges", {"body": body})["edges"],
        faces,
    )
    picks = [next(iter(profile_faces(name, observed))) for name in selected]
    assert len(set(picks)) == len(selected)
    return picks


def test_nominal_socket_key_section_clearance(native_case, native_session, native_query):
    """Given: The catalog's nominal socket, relieved opening and six-sided key.
    When: Draft both socket flanks and all four key flank and neck faces.
    Then: Measured independent sections give the predicted positive clearance.
    """
    center = -20
    key_outer, key_inner = 33.2, 24
    socket_outer, socket_inner = 34.2, 22
    bottom, shoulder, top = 10.2, 12.25, 13.5
    neck, foot, flare = 2.75, 3.775, 0.5
    angle = -math.degrees(math.atan(0.1))
    flank = 0.1 * math.sqrt(1 + flare**2)
    neck_rate = 0.1
    relief_z = 12.5
    samples = [
        (x, z)
        for x in (24.05, 29, 33.15)
        for z in (10.25, 11, 12.24, 12.49, 12.51, 12.95)
    ]

    def contour(points):
        names = tuple(f"s{i}" for i in range(len(points)))
        return ContourIR(
            tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)),
            tuple(LineSegmentIR(name) for name in names),
        ), names

    def widths(backend, name, stations, expected):
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": [name],
                "clouds": False,
                "rays": [
                    {"origin": [x, center + sign * 20, z], "dir": [0, -sign, 0]}
                    for x, z in stations
                    for sign in (-1, 1)
                ],
            },
        )["hits"]
        assert len(hits) == 2 * len(stations)
        result = {}
        for (x, z), left, right in zip(stations, hits[::2], hits[1::2], strict=True):
            half = expected(x, z)
            assert left["point"] == pytest.approx([x, center - half, z], abs=1e-5)
            assert right["point"] == pytest.approx([x, center + half, z], abs=1e-5)
            result[(x, z)] = (center - left["point"][1], right["point"][1] - center)
        return result

    def drafted_widths(name, points, selected, outer, inner, expected, volume):
        output, command = native_case(f"nominal_draft_{name}")
        profile, names = contour(points)
        source = ShapeIR(
            ExtrudeIR(
                SketchIR(name, Plane.YZ, (profile,), offset=outer),
                outer - inner,
                direction=Direction.NEGATIVE,
            ),
            name=name,
        )
        with native_session(output, command, role="build") as backend:
            result = backend.execute(ModelIR((source,)))
            faces = _observed_profile_faces(
                backend, native_query, result, source, names, selected, name
            )
            applied = native_query(
                backend,
                "solid.draft",
                {
                    "body": name,
                    "faces": faces,
                    "angle": angle,
                    "neutral": {"origin": [outer, 0, 0], "normal": [1, 0, 0]},
                    "pull": [-1, 0, 0],
                },
            )
            assert applied["changed_bodies"] == [name]
            assert applied["created_bodies"] == applied["removed_bodies"] == []
            (body,) = backend.measure()
            assert body.name == name and body.closed
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
            assert body.minimum[0] == pytest.approx(inner, abs=1e-5)
            assert body.maximum[0] == pytest.approx(outer, abs=1e-5)
            assert body.minimum[2] == pytest.approx(min(z for _, z in points))
            assert body.maximum[2] == pytest.approx(max(z for _, z in points))
            measured = widths(backend, name, samples, expected)
            backend.save(output / "model.sc")
        return measured

    socket_bottom, socket_top = 9.9, 14
    upper = 2.1
    lower = upper + (socket_top - socket_bottom) * flare
    socket_length = socket_outer - socket_inner
    socket_volume = (
        socket_length * (socket_top - socket_bottom) * (lower + upper)
        + (socket_top - socket_bottom) * socket_length**2 * flank
    )
    socket_width = drafted_widths(
        "Socket",
        (
            (center - lower, socket_bottom),
            (center + lower, socket_bottom),
            (center + upper, socket_top),
            (center - upper, socket_top),
        ),
        ("s1", "s3"),
        socket_outer,
        socket_inner,
        lambda x, z: upper + (socket_top - z) * flare + (socket_outer - x) * flank,
        socket_volume,
    )
    length = key_outer - key_inner
    height = top - bottom
    delta = foot - neck
    c = flank - neck_rate
    key_volume = (
        2 * height * (neck * length + neck_rate * length**2 / 2)
        + (delta**2 * length + delta * c * length**2 + c**2 * length**3 / 3)
        / flare
    )
    key_width = drafted_widths(
        "Key",
        (
            (center - foot, bottom),
            (center + foot, bottom),
            (center + neck, shoulder),
            (center + neck, top),
            (center - neck, top),
            (center - neck, shoulder),
        ),
        ("s1", "s2", "s4", "s5"),
        key_outer,
        key_inner,
        lambda x, z: max(
            neck + neck_rate * (key_outer - x),
            foot + flank * (key_outer - x) - flare * (z - bottom),
        ),
        key_volume,
    )
    relief_outer_half = upper + (socket_top - relief_z) * flare
    relief_inner_half = relief_outer_half + socket_length * flank
    relief_profile, _ = contour(
        (
            (socket_outer, center - relief_outer_half),
            (socket_outer, center + relief_outer_half),
            (socket_inner, center + relief_inner_half),
            (socket_inner, center - relief_inner_half),
        )
    )
    relief = ShapeIR(
        ExtrudeIR(
            SketchIR("Relief", Plane.XY, (relief_profile,), offset=relief_z),
            socket_top - relief_z,
        ),
        name="Relief",
    )
    output, command = native_case("nominal_draft_relief")
    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((relief,)))
        (body,) = backend.measure()
        assert body.name == "Relief" and body.closed
        assert body.volume_mm3 == pytest.approx(
            socket_length * (relief_outer_half + relief_inner_half) * (socket_top - relief_z),
            abs=1e-4,
            rel=0,
        )
        relief_width = widths(
            backend,
            "Relief",
            [(x, z) for x, z in samples if z > relief_z],
            lambda x, z: relief_outer_half + (socket_outer - x) * flank,
        )
        backend.save(output / "model.sc")

    gaps = []
    for x, z in samples:
        for side in (0, 1):
            aperture = socket_width[(x, z)][side]
            if z > relief_z:
                aperture = max(aperture, relief_width[(x, z)][side])
            clearance = aperture - key_width[(x, z)][side]
            assert 0.21 < clearance < 0.34
            gaps.append(clearance)
    assert shoulder + (flank - neck_rate) * length / flare < relief_z
    assert shoulder + flank * length / flare > top
    print("NOMINAL_CLEARANCE_MM", min(gaps), max(gaps))

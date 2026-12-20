"""Verify selected-face Draft through neutral intent and SolidCraft."""

import math

import pytest

from cbpf.ir import BoxIR, DraftIR, ExtrudeIR, ModelIR, Shape3DIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Faces, Plane


@pytest.mark.verifies("VER-DRAFT-GEOMETRY", id="TEST-DRAFT-GEOMETRY")
@pytest.mark.parametrize("pull_sign", [1, -1])
def test_draft_saved_geometry(pull_sign, native_case, native_session, native_query):
    """Given: A variable-size prism with a translated neutral plane.
    When: Draft two flanks and edit the dimensions, angle and plane.
    Then: The independent volume and side sections survive every reopen.
    """
    output, command = native_case(f"adapter_draft_{pull_sign}")
    path = output / "model.sc"
    width = ParameterIR("width_mm", LiteralIR(12), "mm")
    length = ParameterIR("length_mm", LiteralIR(20), "mm")
    offset = ParameterIR("neutral_mm", LiteralIR(2), "mm")
    angle = ParameterIR("draft_deg", LiteralIR(5), "deg")
    source = Shape3DIR(BoxIR(length, width, 6), position=(10, 0, 0), name="Slide")
    other = Shape3DIR(BoxIR(5, 5, 5), position=(10, 30, 0), name="Other")
    model = ModelIR(
        (
            Shape3DIR(
                DraftIR(
                    source,
                    angle,
                    (Faces.FRONT, Faces.BACK),
                    ConstructionPlaneIR(Plane.YZ, moves=((offset, 0, 0),)),
                    None if pull_sign == 1 else (-1, 0, 0),
                ),
                name="Slide",
            ),
            other,
        )
    )

    def verify(backend, width, length, offset, angle):
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"Slide", "Other"}
        body, other = bodies["Slide"], bodies["Other"]
        assert body.closed and other.closed
        assert other.volume_mm3 == pytest.approx(125)
        assert other.minimum == pytest.approx((7.5, 27.5, -2.5))
        assert other.maximum == pytest.approx((12.5, 32.5, 2.5))
        factor = pull_sign * math.tan(math.radians(angle))
        volume = 6 * length * (width - 2 * (10 - offset) * factor)
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(10 - length / 2)
        assert body.maximum[0] == pytest.approx(10 + length / 2)
        assert body.minimum[2] == pytest.approx(-3)
        assert body.maximum[2] == pytest.approx(3)
        stations = [10 + length * frac for frac in (-0.4, 0, 0.4)]
        if 10 - length / 2 < offset < 10 + length / 2:
            stations.append(offset)
        samples = [(x, sign) for x in stations for sign in (-1, 1)]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Slide"],
                "clouds": False,
                "rays": [
                    {"origin": [x, sign * 20, 0], "dir": [0, -sign, 0]}
                    for x, sign in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, sign) in zip(hits, samples, strict=True):
            assert hit["point"] == pytest.approx(
                [x, sign * (width / 2 - (x - offset) * factor), 0],
                abs=1e-5,
            )

        planes = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        assert len(planes) == 6
        for axis, value, sign in (
            (0, 10 - length / 2, -1),
            (0, 10 + length / 2, 1),
            (2, -3, -1),
            (2, 3, 1),
        ):
            normal = [sign if i == axis else 0 for i in range(3)]
            selected = [
                face for face in planes if face["plane_normal"] == pytest.approx(normal)
            ]
            assert len(selected) == 1
            assert selected[0]["point"][axis] == pytest.approx(value, abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        verify(backend, 12, 20, 2, 5)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, 12, 20, 2, 5)
        for name, expression, w, length, offset, angle in (
            ("width_mm", "8 mm", 8, 20, 2, 5),
            ("length_mm", "12 mm", 8, 12, 2, 5),
            ("neutral_mm", "6 mm", 8, 12, 6, 5),
            ("draft_deg", "-5 deg", 8, 12, 6, -5),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": expression},
            )
            assert result["errors"] == []
            verify(backend, w, length, offset, angle)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend, w, length, offset, angle)


@pytest.mark.verifies("VER-DRAFT-AMBIGUOUS", id="TEST-DRAFT-ABSENT-FACE")
def test_draft_refuses_absent_cardinal_face(native_case, native_session):
    """Given: A trapezoid with inclined rather than cardinal side faces.
    When: Request a cardinal side for Draft.
    Then: The resolver rejects it rather than selecting an inclined face.
    """
    output, command = native_case("draft_absent_face")
    sketch = SketchIR(
        "Trapezoid",
        Plane.YZ,
        (
            ContourIR(
                tuple(
                    ContourVertexIR(point, f"v{i}")
                    for i, point in enumerate(((-6, 0), (6, 0), (9, 6), (-9, 6)))
                ),
                tuple(LineSegmentIR(f"s{i}") for i in range(4)),
            ),
        ),
    )
    source = Shape3DIR(ExtrudeIR(sketch, 20))
    model = ModelIR((Shape3DIR(DraftIR(source, 5, (Faces.FRONT,), Plane.YZ)),))
    with native_session(output, command) as backend:
        with pytest.raises(ForgeError) as caught:
            backend.execute(model)
        assert caught.value.code == "FACE_NOT_FOUND"


@pytest.mark.verifies("VER-DRAFT-GEOMETRY", id="TEST-DRAFT-STANDARD-PLANES")
@pytest.mark.parametrize(
    "plane,position,faces",
    [
        (Plane.XY, (0, 0, 10), (Faces.LEFT, Faces.RIGHT)),
        (Plane.XZ, (0, -10, 0), (Faces.LEFT, Faces.RIGHT)),
        (Plane.YZ, (10, 0, 0), (Faces.FRONT, Faces.BACK)),
    ],
)
def test_draft_standard_plane_default_pull(
    plane, position, faces, native_case, native_session
):
    """Given: A cube lying on the positive side of a standard plane.
    When: Draft its two opposite sides without an explicit pull.
    Then: The volume shrinks along the CBPF plane normal.
    """
    output, command = native_case(f"draft_standard_{plane.value}")
    source = Shape3DIR(BoxIR(20, 20, 20), position=position, name="Block")
    model = ModelIR((Shape3DIR(DraftIR(source, 5, faces, plane), name="Block"),))
    with native_session(output, command) as backend:
        backend.execute(model)
        (body,) = backend.measure()
        assert body.name == "Block" and body.closed
        assert body.volume_mm3 == pytest.approx(
            8000 * (1 - math.tan(math.radians(5))), abs=1e-4, rel=0
        )


@pytest.mark.verifies("VER-DRAFT-PROFILE-GEOMETRY", id="TEST-DRAFT-PROFILE-GEOMETRY")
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
    source = Shape3DIR(
        ExtrudeIR(sketch, length, direction=Direction.NEGATIVE), name="Slide"
    )
    other = Shape3DIR(BoxIR(5, 5, 5), position=(10, 30, 0), name="Other")
    angle = ParameterIR("draft_deg", LiteralIR(-5), "deg")
    neutral = ParameterIR("neutral_mm", LiteralIR(24), "mm")
    drafted = Shape3DIR(
        DraftIR(
            source,
            angle,
            ("s1", "s3"),
            ConstructionPlaneIR(Plane.YZ, moves=((neutral, 0, 0),)),
            (-1, 0, 0),
        ),
        name="Slide",
    )
    model = ModelIR((drafted, other))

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
        samples = [(x, z, sign) for x in stations for z in (1, 5) for sign in (-1, 1)]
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
            assert hit["point"] == pytest.approx([x, -15 + sign * half, z], abs=1e-5)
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
        backend.execute(model)
        commands = [item.to_dict() for item in backend.last_commands]
        (draft,) = [row for row in commands if row["command"] == "solid.draft"]
        assert draft["params"]["body"] == "Slide"
        assert draft["params"]["angle"] == "draft_deg"
        assert draft["params"]["pull"] == [-1, 0, 0]
        names = draft["params"]["faces"]
        assert len(names) == len(set(names)) == 2
        verify(backend, 20, 24, -5)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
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


@pytest.mark.verifies("VER-DRAFT-PROFILE-MIXED", id="TEST-DRAFT-PROFILE-MIXED")
@pytest.mark.parametrize("duplicate", [False, True])
def test_named_and_cardinal_draft(duplicate, native_case, native_session):
    """Given: A direct rectangular contour extrusion with a named right side.
    When: Draft that side and a distinct or coincident cardinal face.
    Then: Draft exactly two sides or refuse the repeated actual face.
    """
    output, command = native_case(f"draft_named_cardinal_{duplicate}")
    points = ((-10, -6), (10, -6), (10, 6), (-10, 6))
    profile = ContourIR(
        tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)),
        tuple(LineSegmentIR(name) for name in ("front", "right", "back", "left")),
    )
    source = Shape3DIR(ExtrudeIR(profile, 6), name="Slide")
    cardinal = Faces.RIGHT if duplicate else Faces.FRONT
    root = Shape3DIR(
        DraftIR(source, 5, ("right", cardinal), Plane.XY),
        name="Slide",
    )
    with native_session(output, command, role="build") as backend:
        if duplicate:
            with pytest.raises(ForgeError) as caught:
                backend.execute(ModelIR((root,)))
            assert caught.value.code == "INVALID_DRAFT"
            assert "same actual face" in str(caught.value)
            return
        backend.execute(ModelIR((root,)))
        (body,) = backend.measure()
        assert body.name == "Slide" and body.closed
        factor = math.tan(math.radians(5))
        expected = 20 * 12 * 6 - 32 * 18 * factor + 72 * factor**2
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        commands = [item.to_dict() for item in backend.last_commands]
        (draft,) = [row for row in commands if row["command"] == "solid.draft"]
        assert len(set(draft["params"]["faces"])) == 2


@pytest.mark.verifies("VER-DRAFT-PROFILE-GEOMETRY", id="TEST-DRAFT-KEY-FOUR-FACES")
def test_draft_four_named_key_faces(native_case, native_session, native_query):
    """Given: A nominal six-sided key with an inclined foot and vertical neck.
    When: Draft all four named flank and neck faces at the insertion angle.
    Then: The shoulder, closed volume and unchanged planes agree after reopen.
    """
    output, command = native_case("draft_four_named_key_faces")
    path = output / "model.sc"
    center, outer, inner = -20, 33.2, 24
    bottom, shoulder, top = 10.2, 12.25, 13.5
    neck, foot, flare = 2.75, 3.775, 0.5
    length = outer - inner
    angle = -math.degrees(math.atan(0.1))
    flank = 0.1 * math.sqrt(1 + flare**2)
    neck_rate = 0.1
    points = (
        (center - foot, bottom),
        (center + foot, bottom),
        (center + neck, shoulder),
        (center + neck, top),
        (center - neck, top),
        (center - neck, shoulder),
    )
    profile = ContourIR(
        tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)),
        tuple(LineSegmentIR(f"s{i}") for i in range(6)),
    )
    source = Shape3DIR(
        ExtrudeIR(
            SketchIR("Key", Plane.YZ, (profile,), offset=outer),
            length,
            direction=Direction.NEGATIVE,
        ),
        name="Key",
    )
    model = ModelIR(
        (
            Shape3DIR(
                DraftIR(
                    source,
                    angle,
                    ("s1", "s2", "s4", "s5"),
                    ConstructionPlaneIR(Plane.YZ, moves=((outer, 0, 0),)),
                    (-1, 0, 0),
                ),
                name="Key",
            ),
        )
    )

    def verify(backend):
        (body,) = backend.measure()
        assert body.name == "Key" and body.closed
        delta = foot - neck
        c = flank - neck_rate
        expected = (
            2 * (top - bottom) * (neck * length + neck_rate * length**2 / 2)
            + (delta**2 * length + delta * c * length**2 + c**2 * length**3 / 3) / flare
        )
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(inner, abs=1e-5)
        assert body.maximum[0] == pytest.approx(outer, abs=1e-5)
        assert body.minimum[2] == pytest.approx(bottom, abs=1e-5)
        assert body.maximum[2] == pytest.approx(top, abs=1e-5)
        samples = []
        for x in (24.05, 29, 33.15):
            d = outer - x
            z_shoulder = shoulder + c * d / flare
            assert z_shoulder < 12.5
            for z in (10.3, z_shoulder - 0.05, z_shoulder + 0.05, 13.3):
                half = max(
                    neck + neck_rate * d, foot + flank * d - flare * (z - bottom)
                )
                for sign in (-1, 1):
                    samples.append((x, z, sign, half))
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Key"],
                "clouds": False,
                "rays": [
                    {"origin": [x, center + sign * 20, z], "dir": [0, -sign, 0]}
                    for x, z, sign, _ in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, z, sign, half) in zip(hits, samples, strict=True):
            assert hit["point"] == pytest.approx([x, center + sign * half, z], abs=1e-5)
        faces = native_query(backend, "model.faces", {"body": "Key"})["faces"]
        assert len(faces) == 8

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        commands = [item.to_dict() for item in backend.last_commands]
        (draft,) = [row for row in commands if row["command"] == "solid.draft"]
        assert draft["params"]["body"] == "Key"
        assert len(set(draft["params"]["faces"])) == 4
        verify(backend)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend)

"""Verify selected-face Draft through neutral intent and SolidCraft."""

import math

import pytest

from cbpf.ir import BoxIR, DraftIR, ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces, Plane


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
    source = ShapeIR(BoxIR(length, width, 6), position=(10, 0, 0), name="Slide")
    other = ShapeIR(BoxIR(5, 5, 5), position=(10, 30, 0), name="Other")
    model = ModelIR(
        (
            ShapeIR(
                DraftIR(
                    source,
                    angle,
                    (Faces.FRONT, Faces.BACK),
                    ConstructionPlaneIR(Plane.YZ, (offset, 0, 0)),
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
    source = ShapeIR(ExtrudeIR(sketch, 20))
    model = ModelIR((ShapeIR(DraftIR(source, 5, (Faces.FRONT,), Plane.YZ)),))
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
    source = ShapeIR(BoxIR(20, 20, 20), position=position, name="Block")
    model = ModelIR((ShapeIR(DraftIR(source, 5, faces, plane), name="Block"),))
    with native_session(output, command) as backend:
        backend.execute(model)
        (body,) = backend.measure()
        assert body.name == "Block" and body.closed
        assert body.volume_mm3 == pytest.approx(
            8000 * (1 - math.tan(math.radians(5))), abs=1e-4, rel=0
        )

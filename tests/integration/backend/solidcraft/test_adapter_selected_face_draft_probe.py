"""Measure selected-face Draft directly on the pinned SolidCraft runtime."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    "slope,neutral_x,pull_sign,use_names",
    [
        (0, 0, 1, True),
        (0, 5, -1, False),
        (0.5, 0, 1, False),
        (0.5, 5, -1, True),
    ],
)
def test_selected_face_draft(
    slope, neutral_x, pull_sign, use_names, native_case, native_session, native_query
):
    """Given: A rectangular or trapezoidal prism with two selected flanks.
    When: Draft around a standard or offset plane, edit and reopen.
    Then: Both flanks, untouched faces and volume match independent geometry.
    """
    output, command = native_case(f"selected_draft_{slope}_{neutral_x}_{pull_sign}")
    path = output / "model.sc"
    points = ((-6, 0), (6, 0), (6 + 6 * slope, 6), (-6 - 6 * slope, 6))
    sketch = SketchIR(
        "Section",
        Plane.YZ,
        (
            ContourIR(
                tuple(ContourVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                tuple(LineSegmentIR(f"s{i}") for i in range(4)),
            ),
        ),
    )
    model = ModelIR((ShapeIR(ExtrudeIR(sketch, 20), name="Slide"),))

    def verify(backend, angle):
        (body,) = backend.measure()
        assert body.name == "Slide" and body.closed
        factor = pull_sign * math.sqrt(1 + slope**2) * math.tan(math.radians(angle))
        volume = 20 * (12 * 6 + slope * 36) - 2 * 6 * 20 * (10 - neutral_x) * factor
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(0, abs=1e-5)
        assert body.maximum[0] == pytest.approx(20, abs=1e-5)
        assert body.minimum[2] == pytest.approx(0, abs=1e-5)
        assert body.maximum[2] == pytest.approx(6, abs=1e-5)
        samples = [
            (x, z, sign)
            for x in (1, 10, 19)
            for z in (1, 5)
            for sign in (-1, 1)
        ]
        rays = [
            {"origin": [x, sign * 30, z], "dir": [0, -sign, 0]}
            for x, z, sign in samples
        ]
        hits = native_query(
            backend, "view.pick", {"bodies": ["Slide"], "clouds": False, "rays": rays}
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, z, sign) in zip(hits, samples, strict=True):
            assert hit["point"] == pytest.approx(
                [x, sign * (6 + slope * z - (x - neutral_x) * factor), z],
                abs=1e-5,
            )
        faces = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        assert len(faces) == 6
        for axis, value, sign in ((0, 0, -1), (0, 20, 1), (2, 0, -1), (2, 6, 1)):
            normal = [sign if i == axis else 0 for i in range(3)]
            selected = [
                face for face in faces if face["plane_normal"] == pytest.approx(normal)
            ]
            assert len(selected) == 1
            assert selected[0]["point"][axis] == pytest.approx(value, abs=1e-5)
        print("DRAFT_WITNESS", slope, neutral_x, pull_sign, angle, volume, body.volume_mm3)

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        verify(backend, 0)
        faces = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        if use_names:
            sides = [
                face
                for face in faces
                if face["plane_normal"] and abs(face["plane_normal"][1]) > 0.8
            ]
            assert len(sides) == 2
            assert all(face["exact"] and face["name"] for face in sides)
            picks = [face["name"] for face in sides]
        else:
            picks = [[10, sign * (6 + 3 * slope), 3] for sign in (-1, 1)]
        native_query(
            backend,
            "parameters.add",
            {"name": "draft_deg", "expression": "5 deg", "unit": "deg"},
        )
        params = {
            "body": "Slide",
            "faces": picks,
            "angle": "draft_deg",
            "neutral": (
                "YZ"
                if neutral_x == 0
                else {"origin": [neutral_x, 0, 0], "normal": [1, 0, 0]}
            ),
        }
        if pull_sign < 0:
            params["pull"] = [-1, 0, 0]
        result = native_query(backend, "solid.draft", params)
        assert result["changed_bodies"] == ["Slide"]
        assert result["created_bodies"] == result["removed_bodies"] == []
        assert result["bodies"] == ["Slide"]
        verify(backend, 5)
        backend.save(path)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, 5)
        for angle in (-4, 8, 5):
            result = native_query(
                backend,
                "parameters.change",
                {"name": "draft_deg", "expression": f"{angle} deg"},
            )
            assert result["errors"] == []
            verify(backend, angle)
            edited = output / f"angle-{angle}.sc"
            backend.save(edited)
            native_query(backend, "doc.open", {"path": str(edited)})
            verify(backend, angle)

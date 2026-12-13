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
from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.geometry import Direction, Edges, Plane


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
            (0, 24 - extent, -1), (0, 24, 1), (2, 0, -1), (2, 6, 1)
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
        bindings = dict(zip(("s0", "s1", "s2", "s3"), curve_ids, strict=True))
        (sketch_id,) = result.created_sketches
        picks_plan = plan_named_edges(
            source,
            Edges.from_profile("s1", "s3"),
            (0, 0, 0),
            ExtrudeTranslator().translate,
        )
        faces = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        observed = observe_named_edges(
            picks_plan,
            bindings,
            native_query(backend, "sketch.inspect", {"sketch": sketch_id}),
            native_query(backend, "model.edges", {"body": "Slide"})["edges"],
            faces,
        )
        picks = [next(iter(profile_faces(name, observed))) for name in ("s1", "s3")]
        assert len(set(picks)) == 2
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

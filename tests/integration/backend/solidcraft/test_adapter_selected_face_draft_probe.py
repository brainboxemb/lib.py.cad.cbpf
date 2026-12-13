"""Measure selected-face Draft directly on the pinned SolidCraft runtime."""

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
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Plane


@pytest.mark.parametrize(
    "slope,neutral_x,pull_sign,use_names",
    [
        (0, 0, 1, True),
        (0, 5, -1, False),
        (0.5, 0, 1, False),
        (0.5, 5, -1, True),
        (0.5, 0, 1, "profile"),
    ],
)
def test_selected_face_draft(
    slope, neutral_x, pull_sign, use_names, native_case, native_session, native_query
):
    """Given: A rectangular or trapezoidal prism with two selected flanks.
    When: Draft around a standard or offset plane, edit and reopen.
    Then: Both flanks, untouched faces and volume match independent geometry.
    """
    output, command = native_case(
        f"selected_draft_{slope}_{neutral_x}_{pull_sign}_{use_names}"
    )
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
    source = ShapeIR(ExtrudeIR(sketch, 20), name="Slide")
    model = ModelIR((source,))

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
        result = backend.execute(model)
        verify(backend, 0)
        faces = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        if use_names == "profile":
            # Use actual sketch creation response IDs, never assumed kernel names.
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
            observed = observe_named_edges(
                picks_plan,
                bindings,
                native_query(backend, "sketch.inspect", {"sketch": sketch_id}),
                native_query(backend, "model.edges", {"body": "Slide"})["edges"],
                faces,
            )
            picks = [
                next(iter(profile_faces(name, observed))) for name in ("s1", "s3")
            ]
            assert len(set(picks)) == 2
        elif use_names:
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


@pytest.mark.parametrize("operation", ["cut", "join"])
def test_drafted_tool_repeat(
    operation, native_case, native_session, native_query
):
    """Given: A stock and independent drafted dovetail tool.
    When: Combine the tool, repeat the observed Combine, and mirror the cut row.
    Then: Every station matches independent volume and side-section checks,
          including edits to the original draft and repeat quantity.
    """
    output, command = native_case(f"drafted_tool_{operation}")
    path = output / "model.sc"
    cut = operation == "cut"
    z0, z1 = (4, 14) if cut else (11, 17)
    slope = -0.1
    center = -15
    lower, upper = 4, 4 + slope * (z1 - z0)
    points = (
        (center - lower, z0),
        (center + lower, z0),
        (center + upper, z1),
        (center - upper, z1),
    )
    section = SketchIR(
        "Dovetail", Plane.YZ,
        (
            ContourIR(
                tuple(ContourVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                tuple(LineSegmentIR(f"s{i}") for i in range(4)),
            ),
        ),
        offset=2,
    )
    stock = ShapeIR(BoxIR(44, 60, 12), position=(0, 0, 6), name="Stock")
    tool = ShapeIR(ExtrudeIR(section, 20), name="Tool")
    base_volume = 44 * 60 * 12

    def verify(backend, angle, count, mirrored=False):
        (body,) = backend.measure()
        assert body.name == "Stock" and body.closed
        low, high = (4, 12) if cut else (12, 17)
        height = high - low
        half = 4 + slope * (low - z0)
        factor = math.sqrt(1 + slope**2) * math.tan(math.radians(angle))
        volume = 20 * (2 * half * height + slope * height**2)
        volume -= height * 400 * factor
        expected = base_volume + (-1 if cut else 1) * count * volume
        if mirrored:
            expected -= count * volume
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        z = (low + high) / 2
        samples = [
            (x_sign, x, center + station * 15, sign)
            for x_sign in ((1, -1) if mirrored else (1,))
            for x in (4, 12, 20)
            for station in range(count)
            for sign in (-1, 1)
        ]
        rays = [
            {
                "origin": [x_sign * x, y if cut else y + sign * 7, z],
                "dir": [0, sign if cut else -sign, 0],
            }
            for x_sign, x, y, sign in samples
        ]
        hits = native_query(
            backend, "view.pick", {"bodies": ["Stock"], "clouds": False, "rays": rays}
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x_sign, x, y, sign) in zip(hits, samples, strict=True):
            half = 4 + slope * (z - z0) - (x - 2) * factor
            assert hit["point"] == pytest.approx(
                [x_sign * x, y + sign * half, z], abs=1e-5
            )
        print("DRAFT_REPEAT", operation, angle, count, mirrored, expected)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock, tool)))
        for name, expression, unit in (
            ("draft_deg", "3 deg", "deg"),
            ("repeat_count", 3, ""),
        ):
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": expression, "unit": unit},
            )
        z = (z0 + z1) / 2
        native_query(
            backend,
            "solid.draft",
            {
                "body": "Tool",
                "faces": [[12, center + sign * (4 + slope * (z - z0)), z]
                          for sign in (-1, 1)],
                "angle": "draft_deg",
                "neutral": {"origin": [2, 0, 0], "normal": [1, 0, 0]},
            },
        )
        applied = native_query(
            backend,
            "solid.combine",
            {
                "target": "Stock", "tools": ["Tool"],
                "operation": operation, "keep_tools": False,
            },
        )
        assert applied["removed_bodies"] == ["Tool"]
        assert applied["changed_bodies"] == ["Stock"]
        verify(backend, 3, 1)
        repeat = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [applied["name"]],
                "count1": "repeat_count",
                "spacing1": 15,
                "dir1": [0, 1, 0],
                "alignment": "right",
                "reversed": False,
            },
        )
        verify(backend, 3, 3)
        if cut:
            native_query(
                backend, "solid.mirror",
                {"features": [applied["name"], repeat["name"]], "plane": "YZ"},
            )
            verify(backend, 3, 3, mirrored=True)
        backend.save(path)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, 3, 3, mirrored=cut)
        for name, expression, angle, count in (
            ("repeat_count", 2, 3, 2),
            ("draft_deg", "-3 deg", -3, 2),
            ("repeat_count", 3, -3, 3),
            ("draft_deg", "3 deg", 3, 3),
        ):
            reply = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": expression},
            )
            assert reply["errors"] == []
            verify(backend, angle, count, mirrored=cut)
            backend.save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend, angle, count, mirrored=cut)


@pytest.mark.parametrize("use_names", [False, True])
def test_draft_follows_source_and_neutral_edits(
    use_names, native_case, native_session, native_query
):
    """Given: A variable-size prism and an unrelated independent body.
    When: Draft two flanks using a variable neutral offset and edit the prism.
    Then: The selected faces follow the source, preserving the other body.
    """
    output, command = native_case(f"draft_source_edits_{use_names}")
    path = output / "model.sc"
    width = ParameterIR("width_mm", LiteralIR(12), "mm")
    length = ParameterIR("length_mm", LiteralIR(20), "mm")
    model = ModelIR((
        ShapeIR(BoxIR(length, width, 6), position=(10, 0, 0), name="Slide"),
        ShapeIR(BoxIR(5, 5, 5), position=(10, 30, 0), name="Other"),
    ))

    def verify(backend, w, length, offset, angle):
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Slide", "Other"}
        body, other = measured["Slide"], measured["Other"]
        assert body.closed and other.closed
        assert other.volume_mm3 == pytest.approx(125, abs=1e-5)
        assert other.minimum == pytest.approx((7.5, 27.5, -2.5))
        assert other.maximum == pytest.approx((12.5, 32.5, 2.5))
        factor = math.tan(math.radians(angle))
        expected = 6 * length * (w - 2 * (10 - offset) * factor)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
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
                [x, sign * (w / 2 - (x - offset) * factor), 0],
                abs=1e-5,
            )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        for name, expression, unit in (
            ("draft_deg", "5 deg", "deg"),
            ("neutral_mm", "2 mm", "mm"),
        ):
            native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": expression, "unit": unit},
            )
        faces = native_query(backend, "model.faces", {"body": "Slide"})["faces"]
        selected = [
            face
            for face in faces
            if face["plane_normal"] and abs(face["plane_normal"][1]) > 0.9
        ]
        assert len(selected) == 2
        assert all(face["exact"] and face["name"] for face in selected)
        picks = (
            [face["name"] for face in selected]
            if use_names
            else [[10, -6, 0], [10, 6, 0]]
        )
        neutral = {"origin": ["neutral_mm", 0, 0], "normal": [1, 0, 0]}
        if use_names:
            # Exercise the actual reusable construction-plane command and ID.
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
            neutral = plane["feature"]
        result = native_query(
            backend,
            "solid.draft",
            {
                "body": "Slide",
                "faces": picks,
                "angle": "draft_deg",
                "neutral": neutral,
            },
        )
        assert result["changed_bodies"] == ["Slide"]
        assert not result["created_bodies"] and not result["removed_bodies"]
        verify(backend, 12, 20, 2, 5)
        backend.save(path)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        verify(backend, 12, 20, 2, 5)
        for name, expression, w, length, offset, angle in (
            ("width_mm", "8 mm", 8, 20, 2, 5),
            ("length_mm", "12 mm", 8, 12, 2, 5),
            ("neutral_mm", "6 mm", 8, 12, 6, 5),
            ("draft_deg", "-5 deg", 8, 12, 6, -5),
            ("width_mm", "12 mm", 12, 12, 6, -5),
            ("length_mm", "20 mm", 12, 20, 6, -5),
            ("neutral_mm", "2 mm", 12, 20, 2, -5),
            ("draft_deg", "5 deg", 12, 20, 2, 5),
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


@pytest.mark.parametrize(
    "point,expected_class",
    [
        ((10, 6, 0), "on"),
        ((10, 5, 0), "inside"),
        ((10, 7, 0), "outside"),
        ((10, 6, 3), "on"),
        ((20, 6, 3), "on"),
        ((10, 27.5, 0), "outside"),
    ],
)
def test_draft_point_selection_observations(
    point, expected_class, native_case, native_session, native_query
):
    """Given: A prism, another body and interior, off-surface or boundary picks.
    When: Observe exact point classification and attempt a raw Draft.
    Then: The classification agrees with the known geometry; retain the
          actual command outcome without asserting unsupported rejection rules.
    """
    output, command = native_case(
        "draft_pick_" + "_".join(str(v) for v in point)
    )
    model = ModelIR(
        (
            ShapeIR(BoxIR(20, 12, 6), position=(10, 0, 0), name="Slide"),
            ShapeIR(BoxIR(5, 5, 5), position=(10, 30, 0), name="Other"),
        )
    )
    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        before = {body.name: body for body in backend.measure()}
        observed = native_query(
            backend,
            "inspect.classify_points",
            {"body": "Slide", "points": [list(point)]},
        )
        assert observed["body"] == "Slide"
        (row,) = observed["results"]
        assert row["class"] == expected_class
        if expected_class == "on":
            assert row["face"]
            assert math.hypot(*row["normal"]) == pytest.approx(1)
        # A single face identity from the classifier is not proof of unique
        # interior membership. Preserve actual raw outcomes for review.
        outcome = {"classification": row}
        try:
            result = native_query(
                backend,
                "solid.draft",
                {
                    "body": "Slide",
                    "faces": [list(point)],
                    "angle": 5,
                    "neutral": "YZ",
                },
            )
            outcome["response"] = result
            assert result["changed_bodies"] == ["Slide"]
            assert not result["created_bodies"] and not result["removed_bodies"]
        except ForgeError as error:
            outcome["refusal"] = str(error)
        after = {body.name: body for body in backend.measure()}
        assert after["Other"].volume_mm3 == pytest.approx(125)
        assert after["Other"].minimum == before["Other"].minimum
        assert after["Other"].maximum == before["Other"].maximum
        assert set(after) == {"Slide", "Other"}
        assert after["Slide"].closed
        if "refusal" in outcome:
            assert after["Slide"].volume_mm3 == pytest.approx(1440)
        elif point == (10, 6, 0):
            assert after["Slide"].volume_mm3 == pytest.approx(
                1440 - 6 * 200 * math.tan(math.radians(5)), abs=1e-4
            )
        outcome["volume_mm3"] = after["Slide"].volume_mm3
        (output / "draft_pick.json").write_text(json.dumps(outcome, indent=2))

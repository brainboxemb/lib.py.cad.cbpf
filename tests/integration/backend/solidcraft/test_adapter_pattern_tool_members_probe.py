"""Research SolidCraft consumption of an independently patterned tool set."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.shared.geometry import Anchor


@pytest.mark.parametrize("cut", [False, True])
def test_pattern_tool_members(cut, native_case, native_session, native_query):
    """Given: A plate and three independently patterned cylindrical tools.
    When: Combine the exact measured tools, save, reopen and edit parameters.
    Then: Fixed-count geometry follows the independent formula; record actual
          count-change membership or rebuild errors without claiming new support.
    """
    operation = "cut" if cut else "join"
    output, command = native_case(f"pattern_tool_members_{operation}")
    design = output / "model.sc"
    height = 5 if cut else 8
    seed_z = 3 if cut else 4
    h = ParameterIR("height_mm", LiteralIR(height), "mm")
    count = ParameterIR("tool_count", LiteralIR(3), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(10), "mm")
    plate = ShapeIR(
        BoxIR(60, 40, 5), position=(30, 20, 0), anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = ShapeIR(
        CylinderIR(4, h), position=(10, 15, seed_z),
        anchor=Anchor.BOTTOM, name="Tool",
    )
    tools = ShapeIR(BodyPatternIR(seed, "linear", (count,), (pitch,), (1, 0, 0)))
    evidence = {"operation": operation, "edits": []}


    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((plate, tools)))
        before = backend.measure()
        assert len(before) == 4
        receiver = next(body for body in before if body.name == "Plate")
        assert receiver.closed and receiver.volume_mm3 == pytest.approx(12000)
        observed_tools = sorted(
            (body for body in before if body.name != "Plate"),
            key=lambda body: body.minimum[0],
        )
        assert [body.minimum[0] for body in observed_tools] == pytest.approx([8, 18, 28])
        assert all(
            body.closed
            and body.volume_mm3 == pytest.approx(4 * math.pi * height)
            and body.minimum[2] == pytest.approx(seed_z)
            for body in observed_tools
        )
        names = [body.name for body in observed_tools]
        assert set(executed.created_bodies) == {"Plate", *names}
        result = native_query(
            backend, "solid.combine",
            {"operation": operation, "target": "Plate", "tools": names,
             "keep_tools": False},
        )
        assert result["changed_bodies"] == ["Plate"]
        assert set(result["removed_bodies"]) == set(names)
        assert not result["created_bodies"] and result["bodies"] == ["Plate"]
        evidence["initial_tools"] = names
        evidence["combine"] = result
        evidence["initial"] = _observe(backend, native_query, cut, 3, 10, height)
        assert evidence["initial"]["matches_expected"]
        backend.save(design)

    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        evidence["reopened"] = _observe(backend, native_query, cut, 3, 10, height)
        assert evidence["reopened"]["matches_expected"]
        for name, value, spacing, size in (
            ("pitch_mm", 12, 12, height),
            ("height_mm", height + 1, 12, height + 1),
            ("pitch_mm", 10, 10, height + 1),
            ("height_mm", height, 10, height),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            row = _observe(backend, native_query, cut, 3, spacing, size)
            row["parameter_reply"] = edit
            evidence["edits"].append(row)
            assert edit["errors"] == [] and row["matches_expected"], row
        for n in (4, 2):
            native_query(backend, "doc.open", {"path": str(design)})
            edit = native_query(
                backend, "parameters.change", {"name": "tool_count", "expression": n}
            )
            row = _observe(backend, native_query, cut, n, 10, height)
            row["parameter_reply"] = edit
            evidence[f"count_{n}"] = row
            saved = output / f"count-{n}.sc"
            backend.save(saved)
            native_query(backend, "doc.open", {"path": str(saved)})
            evidence[f"count_{n}_reopened"] = _observe(backend, native_query, cut, n, 10, height)
            edit = native_query(
                backend, "parameters.change", {"name": "tool_count", "expression": 3}
            )
            restored = _observe(backend, native_query, cut, 3, 10, height)
            restored["parameter_reply"] = edit
            evidence[f"count_{n}_restored"] = restored
    (output / "pattern-members.json").write_text(json.dumps(evidence, indent=2))
    print("PATTERN_MEMBERS_RESULT", json.dumps({
        key: {"matches_expected": row["matches_expected"],
              "bodies": [(body["name"], body["volume_mm3"]) for body in row["bodies"]],
              "errors": row.get("parameter_reply", {}).get("errors")}
        for key, row in evidence.items()
        if isinstance(row, dict) and "matches_expected" in row
    }))


@pytest.mark.parametrize("cut", [False, True])
def test_applied_pattern_alternative(cut, native_case, native_session, native_query):
    """Given: The same plate, cylinder seed and editable stations as the tool set.
    When: Apply the seed, then repeat its exact feature on the same receiver.
    Then: Compare all dimensions, count growth/shrink and saved reopen to the
          same independent expectations, without changing ordinary Shape semantics.
    """
    operation = "cut" if cut else "join"
    output, command = native_case(f"pattern_applied_alternative_{operation}")
    design = output / "model.sc"
    height = 5 if cut else 8
    seed_z = 3 if cut else 4
    h = ParameterIR("height_mm", LiteralIR(height), "mm")
    count = ParameterIR("tool_count", LiteralIR(3), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(10), "mm")
    plate = ShapeIR(
        BoxIR(60, 40, 5), position=(30, 20, 0), anchor=Anchor.BOTTOM,
        name="Plate",
    )
    seed = ShapeIR(
        CylinderIR(4, h), position=(10, 15, seed_z), anchor=Anchor.BOTTOM,
    )
    applied = ShapeIR(BooleanIR(plate, seed, operation))
    pattern = ShapeIR(
        BodyPatternIR(
            applied, "rectangular", (count, 1), (pitch, 20),
            (1, 0, 0), direction2=(0, 1, 0),
            alignment=("start", "start"), reversed=(False, False),
            source_step=0 if cut else None,
            operation_ref=None if cut else 0,
        )
    )
    observations = []
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((pattern,)))
        assert executed.created_bodies == ("Plate",)
        commands = [c.to_dict() for c in backend.last_commands]
        (seed_command,) = [c for c in commands if c["command"] == "solid.cylinder"]
        assert seed_command["params"]["operation"] == operation
        assert seed_command["params"]["targets"] == ["Plate"]
        (repeat,) = [
            c for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert len(repeat["params"]["features"]) == 1
        assert "bodies" not in repeat["params"]
        assert not any(c["command"] == "solid.combine" for c in commands)
        initial = _observe(backend, native_query, cut, 3, 10, height)
        assert initial["matches_expected"], initial
        observations.append(initial)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        reopened = _observe(backend, native_query, cut, 3, 10, height)
        assert reopened["matches_expected"], reopened
        observations.append(reopened)
        for name, value, n, spacing, size in (
            ("tool_count", 4, 4, 10, height),
            ("pitch_mm", 12, 4, 12, height),
            ("height_mm", height + 1, 4, 12, height + 1),
            ("tool_count", 2, 2, 12, height + 1),
            ("tool_count", 1, 1, 12, height + 1),
            ("tool_count", 3, 3, 12, height + 1),
            ("pitch_mm", 10, 3, 10, height + 1),
            ("height_mm", height, 3, 10, height),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            row = _observe(backend, native_query, cut, n, spacing, size)
            row["parameter_reply"] = edit
            assert edit["errors"] == [] and row["matches_expected"], row
            observations.append(row)
            if name == "tool_count":
                saved = output / f"applied-{n}.sc"
                backend.save(saved)
                native_query(backend, "doc.open", {"path": str(saved)})
                row = _observe(backend, native_query, cut, n, spacing, size)
                assert row["matches_expected"], row
                observations.append(row)
        # At pitch 30 the third station is x=70, entirely outside the plate.
        # This is a diagnostic of rebuild behavior, not a support assertion.
        outside = native_query(
            backend, "parameters.change", {"name": "pitch_mm", "expression": 30}
        )
        outside_row = {
            "requested_centers_x": [10, 40, 70],
            "parameter_reply": outside,
            "bodies": [asdict(body) for body in backend.measure()],
            "timeline": native_query(backend, "document.inspect", {}),
        }
        (output / "outside-station.json").write_text(json.dumps(outside_row, indent=2))
        restored = native_query(
            backend, "parameters.change", {"name": "pitch_mm", "expression": 10}
        )
        row = _observe(backend, native_query, cut, 3, 10, height)
        assert restored["errors"] == [] and row["matches_expected"], row
        observations.append(row)
    (output / "applied-pattern.json").write_text(json.dumps(observations, indent=2))


def _observe(backend, query, cut, n, spacing, size):
    seed_z = 3 if cut else 4
    bodies = backend.measure()
    expected = 12000 + n * math.pi * 4 * (-2 if cut else size - 1)
    receiver = next((body for body in bodies if body.name == "Plate"), None)
    row = {
        "count": n,
        "pitch_mm": spacing,
        "height_mm": size,
        "expected_mm3": expected,
        "bodies": [asdict(body) for body in bodies],
        "timeline": query(backend, "document.inspect", {}),
    }
    if receiver is not None:
        topology = query(backend, "model.faces", {"body": "Plate"})
        centers = sorted({
            (round(face["cylinder"]["origin"][0], 6),
             round(face["cylinder"]["origin"][1], 6))
            for face in topology["faces"]
            if face.get("cylinder")
            and math.isclose(face["cylinder"]["radius"], 2, abs_tol=1e-6)
        })
        row["centers"] = centers
        row["matches_expected"] = (
            len(bodies) == 1
            and receiver.closed
            and math.isclose(receiver.volume_mm3, expected, rel_tol=0, abs_tol=1e-4)
            and centers == [(10 + i * spacing, 15) for i in range(n)]
            and receiver.minimum == pytest.approx((0, 0, 0), abs=1e-5)
            and receiver.maximum == pytest.approx((60, 40, 5 if cut else seed_z + size), abs=1e-5)
        )
    else:
        row["matches_expected"] = False
    return row



def test_attached_annular_applied_alternative(
    native_case, native_query, forge_session
):
    """Given: A shell-floor annular join in the requested mounting-post layout.
    When: Repeat the exact feature, edit count, pitch, height and wall, reopen.
    Then: The receiver remains closed and all measured posts follow the floor.
    """
    output, command = native_case("pattern_applied_attached_annulus")
    design = output / "model.sc"
    source = """
from cbpf import Anchor, Box, Circle2D, Edges, Faces, Sketch

height_mm = 4
pitch_x_mm = 58
pitch_y_mm = 49
count_x_count = 2
wall_mm = 2

plate = Box(95, 66, 24, anchor=Anchor.BOTTOM, name="Tray")
plate = plate.fillet(5, edges=Edges.VERTICAL)
plate = plate.shell(wall_mm, open=Faces.TOP)
with Sketch("Seed", plane=plate.face(Faces.INNER_BOTTOM)) as sketch:
    Circle2D(d=6).move(-39, -24.5)
    Circle2D(d=2.5).move(-39, -24.5)
post = sketch.extrude(height_mm)
plate = plate + post
plate = plate.rectangular_pattern(
    post, count=(count_x_count, 2), spacing=(pitch_x_mm, pitch_y_mm)
)
"""
    observations = []

    def verify(forge, backend, count, pitch, height, wall):
        (body,) = forge.measure()
        assert body.name == "Tray" and body.closed
        assert body.minimum == pytest.approx((-47.5, -33, 0))
        assert body.maximum == pytest.approx((47.5, 33, 24))
        outer = 95 * 66 - (4 - math.pi) * 25
        inner = (95 - 2 * wall) * (66 - 2 * wall) - (4 - math.pi) * (5 - wall) ** 2
        expected = 24 * outer - (24 - wall) * inner
        expected += count * 2 * math.pi * (9 - 1.25**2) * height
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        points = [
            (-39 + i * pitch + offset, -24.5 + j * 49)
            for i in range(count)
            for j in range(2)
            for offset in (0, 2, 4)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": [body.name],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 34], "dir": [0, 0, -1]}
                    for x, y in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [wall, wall + height, wall] * (count * 2)
        )
        observations.append(
            {
                "count_x": count,
                "pitch_x_mm": pitch,
                "height_mm": height,
                "wall_mm": wall,
                "expected_mm3": expected,
                "measured_mm3": body.volume_mm3,
                "hits": hits,
            }
        )

    with forge_session(output, command, "initial-session.json") as (forge, backend):
        model = forge.load_model(source, filename="attached_annular_probe.py")
        assert len(model.objects) == 1
        result = forge.execute(model)
        assert result.created_bodies == ("Tray",)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [item for item in commands if item["command"] == "solid.extrude"]
        assert seed["params"]["operation"] == "join"
        assert seed["params"]["targets"] == ["Tray"]
        (repeat,) = [
            item for item in commands if item["command"] == "solid.pattern.rectangular"
        ]
        assert len(repeat["params"]["features"]) == 1
        assert "bodies" not in repeat["params"]
        assert not any(item["command"] == "solid.combine" for item in commands)
        verify(forge, backend, 2, 58, 4, 2)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design.resolve())})
        verify(fresh, backend, 2, 58, 4, 2)
        for name, value, expected in (
            ("pitch_x_mm", 29, (2, 29, 4, 2)),
            ("count_x_count", 3, (3, 29, 4, 2)),
            ("height_mm", 5, (3, 29, 5, 2)),
            ("wall_mm", 3, (3, 29, 5, 3)),
            ("pitch_x_mm", 27, (3, 27, 5, 3)),
            ("count_x_count", 1, (1, 27, 5, 3)),
            ("count_x_count", 3, (3, 27, 5, 3)),
            ("count_x_count", 2, (2, 27, 5, 3)),
            ("pitch_x_mm", 58, (2, 58, 5, 3)),
            ("wall_mm", 2, (2, 58, 5, 2)),
            ("height_mm", 4, (2, 58, 4, 2)),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(fresh, backend, *expected)
            if name == "count_x_count":
                saved = output / f"count-{len(observations)}.sc"
                fresh.save(saved)
                native_query(backend, "doc.open", {"path": str(saved.resolve())})
                verify(fresh, backend, *expected)
        restored = output / "attached-restored.sc"
        fresh.save(restored)
        native_query(backend, "doc.open", {"path": str(restored.resolve())})
        verify(fresh, backend, 2, 58, 4, 2)
    (output / "attached-annulus.json").write_text(json.dumps(observations, indent=2))

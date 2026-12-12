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


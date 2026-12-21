"""Native Hinge source-geometry and saved-motion acceptance."""

import itertools
import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, JointIR, OccurrenceIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.shape import BooleanIR
from cbpf.shared.geometry import Anchor, Axis
from cbpf.shared.geometry.anchor_frame import AnchorFrame


@pytest.mark.parametrize("linked", [False, True])
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-NATIVE", id="TEST-HINGE-NATIVE")
def test_native_hinge_motion(linked, native_case, native_session, native_query):
    """Given: Actual two fused Hinge leaves, bottom-rim outward -X axis and source clocking.
    When: Execute neutral IR, drive limits and intermediate angles, save/reopen.
    Then: Preserve source transforms, exact identities, volume and native motion.
    """
    output, command = native_case("hinge_linked" if linked else "hinge")
    query = native_query
    fixed = _leaf("LeafA")
    moving = (
        OccurrenceIR(fixed, "LeafB", inherit_pose=False) if linked else _leaf("LeafB")
    )
    joint = JointIR(fixed, moving, "hinge_axis", "hinge_axis", "Hinge", 60, (0, 180))
    path = output / "hinge.sc"
    model = ModelIR((fixed, moving, joint))
    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert len(result.created_components) == (1 if linked else 2)
        assert len(result.created_occurrences) == int(linked)
        a = result.created_components[0].occurrence
        b = (
            result.created_occurrences[0].occurrence
            if linked
            else result.created_components[1].occurrence
        )
        assert a != b
        if linked:
            assert (
                result.created_occurrences[0].component
                == result.created_components[0].component
            )
        else:
            assert (
                result.created_components[0].component
                != result.created_components[1].component
            )
        commands = [c.to_dict() for c in backend.last_commands]
        assert not any(c["command"] == "occurrence.move" for c in commands)
        (created,) = [c["params"] for c in commands if c["command"] == "joint.create"]
        assert created["values"] == [60]
        assert created["limits"] == [[0, 180]]
        assert created["a"]["occurrence"] == a
        assert created["b"]["occurrence"] == b
        (observed,) = query(backend, "joint.inspect", {})["joints"]
        identity = observed["id"]
        _verify(backend, query, a, b, identity, 60)
        for requested, expected in (
            (0, 0),
            (90, 90),
            (180, 180),
            (181, 180),
            (-1, 0),
            (60, 60),
            (90, 90),
        ):
            _drive(backend, query, identity, requested, expected)
            _verify(backend, query, a, b, identity, expected)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        _verify(backend, query, a, b, identity, 90)
        for value in (0, 180, 60):
            _drive(backend, query, identity, value, value)
            _verify(backend, query, a, b, identity, value)
        backend.save(output / "restored.sc")
        bodies = backend.measure()
    for name, value in (
        ("ir.json", model.to_dict()),
        ("execution.json", {**asdict(result), "status": "passed"}),
        (
            "verification.json",
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in bodies],
            },
        ),
    ):
        (output / name).write_text(json.dumps(value, indent=2))


def _leaf(name):
    # Source: catalog models/basic/hinge/reference/SOURCE.md, not a box surrogate.
    plate = Shape3DIR(BoxIR(40, 30, 3), position=(20, 15, 0), anchor=Anchor.BOTTOM)
    knuckle = Shape3DIR(
        CylinderIR(8, 40, Axis.X), position=(0, 33, 4), anchor=Anchor.LEFT
    )
    return ComponentIR(
        "HingeLeaf",
        (Shape3DIR(BooleanIR(plate, knuckle)),),
        occurrence_name=name,
        anchors=(("hinge_axis", AnchorFrame((0, 33, 4), (-1, 0, 0), (0, 0, -1))),),
    )


def _drive(backend, query, identity, requested, expected):
    reply = query(backend, "joint.drive", {"joint": identity, "value": requested})
    assert reply["errors"] == reply["conflicts"] == []
    assert reply["joint"] == identity
    assert reply["stopped_by_contact"] is None
    assert reply["stopped_by_loop"] is None
    assert reply["values"][0]["value"] == pytest.approx(expected)
    if requested != expected:
        (held,) = reply["held"]
        assert held["requested"] == pytest.approx(requested)
        assert held["value"] == pytest.approx(expected)
        assert reply["warnings"]


def _verify(backend, query, a, b, identity, angle):
    (joint,) = query(backend, "joint.inspect", {"joint": identity})["joints"]
    assert joint["id"] == identity and joint["name"] == "Hinge"
    assert joint["type"] == "revolute" and not joint["flip"]
    assert joint["errors"] == joint["conflicts"] == []
    assert joint["dofs"] == ["angle"]
    assert joint["a"]["occurrence"] == a and joint["b"]["occurrence"] == b
    assert joint["a"]["resolves"] and joint["b"]["resolves"]
    (value,) = joint["values"]
    assert value["value"] == pytest.approx(angle)
    assert value["unit"] == "deg" and value["limits"] == [0, 180]
    tree = query(backend, "component.list", {})
    occurrences = {
        item["id"]: item
        for component in tree["components"]
        if component["id"] != 0
        for item in component.get("occurrences", [])
    }
    assert set(occurrences) == {a, b}
    assert occurrences[a]["grounded"] and not occurrences[b]["grounded"]
    for row, expected in zip(
        occurrences[a]["transform"],
        ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]),
        strict=True,
    ):
        assert row == pytest.approx(expected, abs=1e-8)
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    ty, tz = 33 * (1 + c) - 4 * s, 4 * (1 - c) - 33 * s
    # SolidCraft component.list is column-major; these are source columns.
    matrix = (
        (-1, 0, 0, 0),
        (0, -c, s, 0),
        (0, s, c, 0),
        (0, ty, tz, 1),
    )
    for actual, expected in zip(occurrences[b]["transform"], matrix, strict=True):
        assert actual == pytest.approx(expected, abs=1e-7)
    if angle == 60:
        source_path = (
            Path(__file__).resolve().parents[4]
            / "examples/hinge/reference/hinge-assembly.json"
        )
        source = json.loads(source_path.read_text())
        for actual, expected in zip(
            occurrences[b]["transform"],
            source["occurrences"][1]["transform"],
            strict=True,
        ):
            assert actual == pytest.approx(expected, abs=1e-7)
    for side in ("a", "b"):
        assert joint[side]["frame"]["origin"] == pytest.approx((0, 33, 4), abs=1e-7)

    # Independent support of the transformed plate and coaxial round knuckle.
    plate = [
        (-x, -c * y + s * z + ty, s * y + c * z + tz)
        for x, y, z in itertools.product((0, 40), (0, 30), (0, 3))
    ]
    minimum = (-40, min(29, *(p[1] for p in plate)), min(0, *(p[2] for p in plate)))
    maximum = (0, max(37, *(p[1] for p in plate)), max(8, *(p[2] for p in plate)))
    child_body, parent_body = sorted(
        backend.measure(), key=lambda body: body.minimum[0]
    )
    for body, low, high in (
        (parent_body, (0, 0, 0), (40, 37, 8)),
        (child_body, minimum, maximum),
    ):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(5576.40676623066, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx(low, abs=1e-5)
        assert body.maximum == pytest.approx(high, abs=1e-5)

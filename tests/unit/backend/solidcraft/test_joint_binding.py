"""Native joint binding uses neutral intent and independent scripted observations."""

from copy import deepcopy

import pytest

from cbpf.backend.core.assembly import plan_assembly
from cbpf.backend.solidcraft.joints import realize_joint
from cbpf.ir.component import ComponentIR, JointIR, PlacementIR
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.shape import Shape3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor_frame import AnchorFrame


@pytest.mark.parametrize(
    "fault",
    [
        None,
        "grounding",
        "joint_id",
        "dof",
        "endpoint",
        "angle",
        "limits",
        "snap",
        "suppressed",
    ],
)
@pytest.mark.verifies("VER-OCCURRENCE-REVOLUTE-BINDING", id="TEST-HINGE-BINDING")
def test_exact_joint_binding_at_nested_world_poses(fault):
    """Given: Neutral local frames under a rotated owner with a placed parent.
    When: Bind observed IDs and inspect a scripted native joint response.
    Then: Preserve world origin requests and reject corrupted observed state.
    """
    frame = AnchorFrame((0, 33, 4), (1, 0, 0), (0, 0, -1))
    fixed = ComponentIR("Fixed", (Shape3DIR(BoxIR(40, 30, 3)),))
    moving = ComponentIR("Moving", (Shape3DIR(BoxIR(40, 30, 3)),))
    fixed_at = PlacementIR(fixed, "at", (10, 0, 0))
    joint = JointIR(fixed, moving, frame, frame, "Hinge", 60, (0, 180))
    owner = ComponentIR("Group", (fixed, fixed_at, moving, joint), assembly=True)
    owner_at = PlacementIR(owner, "at", (100, 20, 30), (0, 0, 90))
    (planned,) = plan_assembly((owner, owner_at)).joints

    # These are independent geometric results: local (0,33,4) becomes
    # (-33,0,4) under a +90 degree Z rotation, then the owner translation
    # and the parent's extra 10 mm along local X are applied.
    axes = {"z": [0, 1, 0], "x": [0, 0, -1]}
    expected = [
        {
            "command": "occurrence.ground",
            "params": {"occurrence": 31, "path": [81, 31], "grounded": True},
        },
        {
            "command": "occurrence.ground",
            "params": {"occurrence": 43, "path": [81, 43], "grounded": False},
        },
        {
            "command": "joint.create",
            "params": {
                "type": "revolute",
                "name": "Hinge",
                "a": {
                    "occurrence": 31,
                    "path": [81, 31],
                    "point": [67, 30, 34],
                    **axes,
                },
                "b": {
                    "occurrence": 43,
                    "path": [81, 43],
                    "point": [67, 20, 34],
                    **axes,
                },
                "angle": 0,
                "values": [60],
                "limits": [[0, 180]],
                "flip": False,
            },
        },
        {"command": "joint.inspect", "params": {"joint": 71}},
    ]
    snap = {"type": "frame", "origin": [0, 33, 4], "x": [0, 0, -1], "z": [1, 0, 0]}
    observed = {
        "id": 71,
        "name": "Hinge",
        "type": "revolute",
        "flip": False,
        "suppressed": False,
        "errors": [],
        "conflicts": [],
        "dofs": ["angle"],
        "a": {
            "component": 17,
            "occurrence": 31,
            "resolves": True,
            "snap": deepcopy(snap),
        },
        "b": {
            "component": 29,
            "occurrence": 43,
            "resolves": True,
            "snap": deepcopy(snap),
        },
        "values": [{"name": "angle", "value": 60, "unit": "deg", "limits": [0, 180]}],
    }
    replies = [
        {"occurrence": 31, "grounded": True, "errors": [], "conflicts": []},
        {"occurrence": 43, "grounded": False, "errors": [], "conflicts": []},
        {
            "joint": 71,
            "name": "Hinge",
            "errors": [],
            "conflicts": [],
            "fixed": [0, 31],
            "dof": [{"occurrence": 43, "dof": 1}],
        },
        {"joints": [observed]},
    ]
    if fault == "grounding":
        replies[0]["grounded"] = False
    elif fault == "joint_id":
        replies[2]["joint"] = True
    elif fault == "dof":
        replies[2]["dof"][0]["dof"] = 0
    elif fault == "endpoint":
        observed["b"]["occurrence"] = 31
    elif fault == "angle":
        observed["values"][0]["value"] = 59
    elif fault == "limits":
        observed["values"][0]["limits"] = None
    elif fault == "snap":
        observed["b"]["snap"]["origin"] = [0, 30, 4]
    elif fault == "suppressed":
        observed["suppressed"] = True

    requests = []

    def send(command):
        index = len(requests)
        requests.append(command.to_dict())
        assert requests[-1] == expected[index]
        return replies[index]

    instances = {id(owner): (12, 81), id(fixed): (17, 31), id(moving): (29, 43)}
    if fault is None:
        realize_joint(planned, instances, send)
        assert requests == expected
    else:
        with pytest.raises(ForgeError) as caught:
            realize_joint(planned, instances, send)
        assert caught.value.code == "BACKEND_INVALID_RESPONSE"
        assert len(requests) == (
            1 if fault == "grounding" else 3 if fault in {"joint_id", "dof"} else 4
        )

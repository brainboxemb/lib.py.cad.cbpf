"""Test-first direct feature mirror protocol with controlled responses."""

import json
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, FeatureMirrorIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    "fault", [None, "created", "removed", "foreign", "unchanged", "feature-id"]
)
@pytest.mark.verifies("VER-FMIRROR-RESPONSE", id="TEST-FMIRROR-RESPONSE")
def test_direct_cut_mirror_uses_observed_feature_identity(fault):
    """Given: A direct cylindrical cut and controlled SolidCraft replies.
    When: Mirror that cut across YZ through the existing scripted connector.
    Then: Bind the observed feature name, retain one receiver, reject bad effects.
    """
    base = ShapeIR(BoxIR(60, 40, 8), name="Plate")
    cutter = ShapeIR(CylinderIR(5, 20), position=(-10, 0, 0))
    cut = ShapeIR(BooleanIR(base, cutter, "cut"))
    model = ModelIR((ShapeIR(FeatureMirrorIR(cut, Plane.YZ, (0,))),))

    box = {
        "command": "solid.box",
        "params": {
            "length": 60,
            "width": 40,
            "height": 8,
            "corner": [-30, -20, -4],
            "operation": "new",
            "body_name": "Plate",
        },
    }
    seed = {
        "command": "solid.cylinder",
        "params": {
            "diameter": 5,
            "height": 20,
            "base": [-10, 0, -10],
            "axis": "Z",
            "operation": "cut",
            "targets": ["Plate"],
        },
    }
    mirror = {
        "command": "solid.mirror",
        "params": {"features": ["Observed cut 42"], "plane": "YZ"},
    }
    created = {
        "bodies": ["Plate"],
        "created_bodies": ["Plate"],
        "changed_bodies": [],
        "removed_bodies": [],
        "feature": 6,
        "name": "Box",
    }
    changed = {
        "bodies": ["Plate"],
        "created_bodies": [],
        "changed_bodies": ["Plate"],
        "removed_bodies": [],
        "feature": 42,
        "name": "Observed cut 42",
    }
    reflected = {**changed, "feature": 43, "name": "Observed mirror 43"}
    if fault == "created":
        reflected.update(bodies=["Plate", "Extra"], created_bodies=["Extra"])
    elif fault == "removed":
        reflected.update(bodies=[], removed_bodies=["Plate"], changed_bodies=[])
    elif fault == "foreign":
        reflected.update(bodies=["Plate", "Foreign"], changed_bodies=["Foreign"])
    elif fault == "unchanged":
        reflected["changed_bodies"] = []
    elif fault == "feature-id":
        reflected["feature"] = True

    fixture = Path(__file__).resolve().parents[3] / "examples/connector-fixture.json"
    exchanges = json.loads(fixture.read_text(encoding="utf-8"))[:2]
    for index, (command, reply) in enumerate(
        [(box, created), (seed, changed), (mirror, reflected)], 2
    ):
        exchanges.append(
            {
                "request": {
                    "jsonrpc": "2.0",
                    "id": index,
                    "method": "tools/call",
                    "params": {"name": "execute", "arguments": command},
                },
                "response": {
                    "jsonrpc": "2.0",
                    "id": index,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(reply)}]
                    },
                },
            }
        )
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    backend.open()
    try:
        if fault is None:
            result = backend.execute(model)
            assert result.created_bodies == ("Plate",)
            assert result.simulated
            assert [item.to_dict() for item in backend.last_commands] == [
                box,
                seed,
                mirror,
            ]
        else:
            with pytest.raises(ForgeError) as caught:
                backend.execute(model)
            assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    finally:
        backend.close()


@pytest.mark.parametrize("prior", ["pattern", "mirror"])
@pytest.mark.parametrize("fault", [None, "id", "name"])
@pytest.mark.verifies(
    "VER-SOLPAT-RECURSIVE-RESPONSE", id="TEST-SOLPAT-RECURSIVE-RESPONSE"
)
def test_recursive_mirror_binds_observed_repeat_name(prior, fault):
    """Given: A direct cut and a repeat with a controlled feature reply.
    When: Mirror only the generated features.
    Then: Bind the observed repeat name, not the original cut or a guessed name.
    """
    base = ShapeIR(BoxIR(60, 40, 8), name="Plate")
    cutter = ShapeIR(CylinderIR(5, 20), position=(-10, -5, 0))
    cut = ShapeIR(BooleanIR(base, cutter, "cut"))
    previous = ShapeIR(
        BodyPatternIR(cut, "linear", (2,), (5,), (1, 0, 0), source_step=0)
        if prior == "pattern"
        else FeatureMirrorIR(cut, Plane.YZ, (0,))
    )
    model = ModelIR((ShapeIR(FeatureMirrorIR(previous, Plane.XZ, (0,))),))
    box = {
        "command": "solid.box",
        "params": {
            "length": 60,
            "width": 40,
            "height": 8,
            "corner": [-30, -20, -4],
            "operation": "new",
            "body_name": "Plate",
        },
    }
    seed = {
        "command": "solid.cylinder",
        "params": {
            "diameter": 5,
            "height": 20,
            "base": [-10, -5, -10],
            "axis": "Z",
            "operation": "cut",
            "targets": ["Plate"],
        },
    }
    first = (
        {
            "command": "solid.pattern.rectangular",
            "params": {
                "alignment": "right",
                "reversed": False,
                "count1": 2,
                "spacing1": 5,
                "dir1": [1, 0, 0],
                "features": ["Observed cut 42"],
            },
        }
        if prior == "pattern"
        else {
            "command": "solid.mirror",
            "params": {"features": ["Observed cut 42"], "plane": "YZ"},
        }
    )
    last = {
        "command": "solid.mirror",
        "params": {"features": ["Observed repeat 71"], "plane": "XZ"},
    }
    created = {
        "bodies": ["Plate"],
        "created_bodies": ["Plate"],
        "changed_bodies": [],
        "removed_bodies": [],
        "feature": 6,
        "name": "Box",
    }
    changed = {
        "bodies": ["Plate"],
        "created_bodies": [],
        "changed_bodies": ["Plate"],
        "removed_bodies": [],
        "feature": 42,
        "name": "Observed cut 42",
    }
    repeated = {**changed, "feature": 71, "name": "Observed repeat 71"}
    if fault == "id":
        repeated["feature"] = True
    elif fault == "name":
        repeated["name"] = ""
    calls = [(box, created), (seed, changed), (first, repeated)]
    if fault is None:
        calls.append((last, {**changed, "feature": 93, "name": "Final repeat 93"}))
    fixture = Path(__file__).resolve().parents[3] / "examples/connector-fixture.json"
    exchanges = json.loads(fixture.read_text(encoding="utf-8"))[:2]
    for index, (command, reply) in enumerate(calls, 2):
        exchanges.append(
            {
                "request": {
                    "jsonrpc": "2.0",
                    "id": index,
                    "method": "tools/call",
                    "params": {"name": "execute", "arguments": command},
                },
                "response": {
                    "jsonrpc": "2.0",
                    "id": index,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(reply)}]
                    },
                },
            }
        )
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    backend.open()
    try:
        if fault is None:
            result = backend.execute(model)
            assert result.created_bodies == ("Plate",)
            assert result.simulated
            assert [item.to_dict() for item in backend.last_commands] == [
                box,
                seed,
                first,
                last,
            ]
            assert result.created_features.count(71) == 1
            assert result.created_features.count(93) == 1
        else:
            with pytest.raises(ForgeError) as caught:
                backend.execute(model)
            assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    finally:
        backend.close()

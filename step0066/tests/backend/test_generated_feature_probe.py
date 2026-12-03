"""Exploratory native feature provenance, not a public selector contract."""

import json

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.edges import adjacent_faces
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_generated_feature_edges(kind):
    output, command = _runtime("generated_feature_" + kind)
    depth = Parameter("depth_mm", 24)
    model = Box(60, 40, depth)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(ModelIR((model.to_ir(),)))
            (name,) = result.created_bodies
            before = _topology(backend, name)
            evidence["before"] = before
            seed = [
                edge
                for edge in before["edges"]
                if edge["mid"] == pytest.approx((30, 20, 0))
            ]
            (edge,) = seed
            params = {
                "body": name,
                "edges": [{"body": name, "index": edge["index"]}],
                "name": "OuterCorner",
                "tangent_chain": False,
            }
            params["radius" if kind == "fillet" else "distance"] = 4
            response = _query(backend, "solid." + kind, params)
            evidence["first"] = response
            feature_id = response["feature"]
            evidence["history"] = _query(
                backend, "timeline.inspect", {"feature": feature_id}
            )
            after = _topology(backend, name)
            evidence["after"] = after
            generated, rails, caps = _generated(before, after, feature_id)
            assert len(generated) == 1
            assert len(rails) == 2
            assert len(caps) == 2
            evidence["generated"] = sorted(generated)
            evidence["rails"] = rails
            evidence["caps"] = caps
            (before_second,) = forge.measure()
            top_cap = [edge for edge in caps if edge["mid"][2] == pytest.approx(12)]
            (selected,) = top_cap
            # Query actual loop on the top face using the cap as the seed.
            (top,) = [
                face
                for face in after["faces"]
                if face["plane_normal"] == pytest.approx([0, 0, 1])
            ]
            loop = _query(
                backend,
                "select.edge_loop",
                {"body": name, "edge": selected["index"], "face": top["index"]},
            )
            evidence["loop"] = loop
            assert len(loop["edges"]) == 5
            assert selected["index"] in loop["edges"]
            assert loop["face"] == top["index"]
            second = _query(
                backend,
                "solid.chamfer",
                {
                    "body": name,
                    "edges": [{"body": name, "index": selected["index"]}],
                    "distance": 0.5,
                    "tangent_chain": False,
                    "name": "GeneratedCapChamfer",
                },
            )
            evidence["second"] = second
            (after_second,) = forge.measure()
            assert after_second.closed
            assert after_second.volume_mm3 < before_second.volume_mm3
            evidence["final"] = _topology(backend, name)
            forge.save(design)
        finally:
            (output / "topology.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            changed = _query(
                reopened, "parameters.change", {"name": "depth_mm", "expression": 30}
            )
            assert changed["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed
            assert edited.volume_mm3 > after_second.volume_mm3
            fresh.save(output / "edited.sc")
            evidence["edited"] = _topology(reopened, name)
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )
            (output / "topology.json").write_text(json.dumps(evidence, indent=2))


def _topology(backend, name):
    return {
        "faces": _query(backend, "model.faces", {"body": name})["faces"],
        "edges": _query(backend, "model.edges", {"body": name})["edges"],
    }


def _generated(before, after, feature_id):
    original = {face["name"] for face in before["faces"]}
    faces = {face["name"]: face for face in after["faces"] if face["exact"]}
    generated = set(faces) - original
    assert generated
    assert all(name.startswith(f"F{feature_id}:") for name in generated)
    rails, caps = [], []
    for edge in after["edges"]:
        adjacent = adjacent_faces(edge["name"], set(faces))
        if adjacent is None or len(adjacent) != 2 or not (adjacent & generated):
            continue
        neighbor = next(iter(adjacent - generated))
        normal = faces[neighbor]["plane_normal"]
        if normal is not None and abs(normal[2]) > 0.999999:
            caps.append(edge)
        else:
            rails.append(edge)
    return generated, rails, caps

"""Native asymmetric chamfer evidence on a single observed cardinal edge."""

import json
import math
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_two_distance_and_flip():
    normals = {}
    for flip in (False, True):
        output, command = _runtime(f"chamfer_asymmetric_{flip}")
        forge = Forge()
        backend = SolidCraftBackend(command, workspace=output)
        forge.configure_backend(backend)
        evidence = {}
        with forge:
            (body,) = forge.execute(ModelIR((Box(80, 50, 15).to_ir(),))).created_bodies
            faces = _query(backend, "model.faces", {"body": body})["faces"]
            edges = _query(backend, "model.edges", {"body": body})["edges"]
            selected = {
                f["name"] for f in faces
                if f["plane_normal"] in ([1, 0, 0], [0, 1, 0])
            }
            assert len(selected) == 2
            (edge,) = [e for e in edges if set(e["name"].split("|")) == selected]
            evidence["source"] = {"faces": faces, "edge": edge}
            for name, value in (("primary_mm", 2), ("secondary_mm", 4)):
                _query(backend, "parameters.add", {
                    "name": name, "expression": value, "unit": "mm",
                })
            result = _query(backend, "solid.chamfer", {
                "body": body,
                "edges": [{"body": body, "index": edge["index"]}],
                "distance": "primary_mm",
                "distance2": "secondary_mm",
                "flip": flip,
                "tangent_chain": False,
            })
            assert result["changed_bodies"] == [body]
            (measured,) = forge.measure()
            assert measured.closed
            assert measured.volume_mm3 == pytest.approx(80 * 50 * 15 - 2 * 4 * 15 / 2)
            observed = _query(backend, "model.faces", {"body": body})["faces"]
            normal = _bevel_normal(observed)
            normals[flip] = normal
            assert sorted(map(abs, normal[:2])) == pytest.approx(
                sorted([2 / math.hypot(2, 4), 4 / math.hypot(2, 4)])
            )
            evidence.update(before=asdict(measured), faces=observed, normal=normal)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        fresh = Forge()
        reopened = SolidCraftBackend(command, workspace=output)
        fresh.configure_backend(reopened)
        with fresh:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            response = _query(reopened, "parameters.change", {
                "changes": {"primary_mm": 3, "secondary_mm": 5},
            })
            assert response["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed and edited.name == body
            assert edited.volume_mm3 == pytest.approx(80 * 50 * 15 - 3 * 5 * 15 / 2)
            updated_faces = _query(reopened, "model.faces", {"body": body})["faces"]
            updated = _bevel_normal(updated_faces)
            assert sorted(map(abs, updated[:2])) == pytest.approx(
                sorted([3 / math.hypot(3, 5), 5 / math.hypot(3, 5)])
            )
            evidence.update(edited=asdict(edited), edited_normal=updated)
            fresh.save(output / "edited.sc")
        (output / "evidence.json").write_text(json.dumps(evidence, indent=2))
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
        (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    assert normals[False][0] == pytest.approx(normals[True][1])
    assert normals[False][1] == pytest.approx(normals[True][0])


def _bevel_normal(faces):
    (normal,) = [
        f["plane_normal"] for f in faces
        if f.get("exact") is True
        and f.get("plane_normal") is not None
        and all(abs(v) > 1e-7 for v in f["plane_normal"][:2])
        and abs(f["plane_normal"][2]) < 1e-7
    ]
    return normal

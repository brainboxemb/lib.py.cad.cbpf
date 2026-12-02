"""Diagnose asymmetric chamfer orientation independently of Forge lowering."""

import json

import pytest
from test_parameters_native import _query, _runtime

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_flip_from_identical_saved_source():
    output, command = _runtime("native_chamfer_flip_binding")
    initial = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(initial)
    with forge:
        (body,) = forge.execute(ModelIR((Box(80, 50, 15).to_ir(),))).created_bodies
        forge.save(output / "source.sc")
    evidence = {}
    try:
        for pick_kind in ("index", "point"):
            for flip in (False, True):
                case = f"{pick_kind}_{flip}"
                backend = SolidCraftBackend(command, workspace=output)
                fresh = Forge()
                fresh.configure_backend(backend)
                with fresh:
                    _query(backend, "doc.open", {"path": str(output / "source.sc")})
                    edges = _query(backend, "model.edges", {"body": body})["edges"]
                    (edge,) = [
                        e for e in edges
                        if all(
                            p[0] == pytest.approx(40) and p[1] == pytest.approx(25)
                            for p in (e["start"], e["end"])
                        )
                    ]
                    picks = (
                        [{"body": body, "index": edge["index"]}]
                        if pick_kind == "index"
                        else [[40, 25, 0]]
                    )
                    params = {
                        "body": body,
                        "edges": picks,
                        "distance": 2,
                        "distance2": 4,
                        "tangent_chain": False,
                    }
                    if flip:
                        params["flip"] = True
                    reply = _query(backend, "solid.chamfer", params)
                    faces = _query(backend, "model.faces", {"body": body})["faces"]
                    (normal,) = [
                        f["plane_normal"] for f in faces
                        if f.get("exact") is True
                        and f.get("plane_normal") is not None
                        and all(abs(v) > 1e-7 for v in f["plane_normal"][:2])
                        and abs(f["plane_normal"][2]) < 1e-7
                    ]
                    (measured,) = fresh.measure()
                    assert measured.closed
                    assert measured.volume_mm3 == pytest.approx(59940)
                    evidence[case] = {
                        "edge": edge,
                        "params": params,
                        "reply": reply,
                        "normal": normal,
                        "trace": backend.trace,
                    }
                    evidence[case]["definition"] = _query(
                        backend, "timeline.inspect", {"feature": "Chamfer1"}
                    )
                    fresh.save(output / f"{case}.sc")
        for kind in ("index", "point"):
            before = evidence[f"{kind}_False"]["normal"]
            after = evidence[f"{kind}_True"]["normal"]
            assert before[:2] == pytest.approx(after[:2][::-1]), evidence
    finally:
        (output / "flip-binding.json").write_text(json.dumps(evidence, indent=2))

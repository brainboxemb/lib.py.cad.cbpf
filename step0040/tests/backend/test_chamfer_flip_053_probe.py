"""Independent native flip orientation probe; not a Forge API qualification."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("pick_kind", ["index", "point"])
def test_flip_from_identical_saved_source(pick_kind):
    output, command = _runtime("native_flip_053_" + pick_kind)
    forge = Forge()
    initial = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(initial)
    with forge:
        (body,) = forge.execute(ModelIR((Box(80, 50, 15).to_ir(),))).created_bodies
        for name, value in (("primary_mm", 2), ("secondary_mm", 4)):
            _query(
                initial,
                "parameters.add",
                {"name": name, "expression": value, "unit": "mm"},
            )
        forge.save(output / "source.sc")

    evidence = {}
    try:
        for flip in (False, True):
            backend = SolidCraftBackend(command, workspace=output)
            fresh = Forge()
            fresh.configure_backend(backend)
            with fresh:
                _query(backend, "doc.open", {"path": str(output / "source.sc")})
                edges = _query(backend, "model.edges", {"body": body})["edges"]
                (edge,) = [
                    edge
                    for edge in edges
                    if all(
                        p[0] == pytest.approx(40) and p[1] == pytest.approx(25)
                        for p in (edge["start"], edge["end"])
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
                    "distance": "primary_mm",
                    "distance2": "secondary_mm",
                    "flip": flip,
                    "tangent_chain": False,
                }
                reply = _query(backend, "solid.chamfer", params)
                assert reply["changed_bodies"] == [body]
                normal = _normal(backend, body, 2, 4)
                (measured,) = fresh.measure()
                assert measured.closed
                assert measured.volume_mm3 == pytest.approx(59940)
                evidence[str(flip)] = {
                    "edge": edge,
                    "params": params,
                    "reply": reply,
                    "normal": normal,
                    "trace": backend.trace,
                }
                path = output / f"flip_{flip}.sc"
                fresh.save(path)
            reopened = SolidCraftBackend(command, workspace=output)
            loaded = Forge()
            loaded.configure_backend(reopened)
            with loaded:
                _query(reopened, "doc.open", {"path": str(path)})
                assert _normal(reopened, body, 2, 4) == pytest.approx(normal)
                for name, value in (("primary_mm", 3), ("secondary_mm", 5)):
                    changed = _query(
                        reopened,
                        "parameters.change",
                        {"name": name, "expression": value},
                    )
                    assert changed["errors"] == []
                edited = _normal(reopened, body, 3, 5)
                (after,) = loaded.measure()
                assert after.closed and after.name == body
                assert after.volume_mm3 == pytest.approx(59887.5)
                evidence[str(flip)]["edited_normal"] = edited
                evidence[str(flip)]["reopen_trace"] = reopened.trace
                loaded.save(output / f"edited_{flip}.sc")
        for key in ("normal", "edited_normal"):
            before = evidence["False"][key]
            after = evidence["True"][key]
            assert before[:2] == pytest.approx(after[:2][::-1]), evidence
    finally:
        (output / "flip-binding.json").write_text(json.dumps(evidence, indent=2))


@pytest.mark.parametrize("pick_kind", ["index", "point"])
def test_flip_top_side_uses_native_up_down_chooser(pick_kind):
    output, command = _runtime("native_flip_053_top_" + pick_kind)
    initial = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(initial)
    with forge:
        (body,) = forge.execute(ModelIR((Box(80, 50, 15).to_ir(),))).created_bodies
        forge.save(output / "source.sc")
    evidence = {}
    try:
        for flip in (False, True):
            backend = SolidCraftBackend(command, workspace=output)
            fresh = Forge()
            fresh.configure_backend(backend)
            with fresh:
                _query(backend, "doc.open", {"path": str(output / "source.sc")})
                edges = _query(backend, "model.edges", {"body": body})["edges"]
                (edge,) = [
                    edge
                    for edge in edges
                    if all(
                        p[1] == pytest.approx(25) and p[2] == pytest.approx(7.5)
                        for p in (edge["start"], edge["end"])
                    )
                ]
                picks = (
                    [{"body": body, "index": edge["index"]}]
                    if pick_kind == "index"
                    else [[0, 25, 7.5]]
                )
                params = {
                    "body": body,
                    "edges": picks,
                    "distance": 2,
                    "distance2": 4,
                    "flip": flip,
                    "tangent_chain": False,
                }
                reply = _query(backend, "solid.chamfer", params)
                assert reply["changed_bodies"] == [body]
                faces = _query(backend, "model.faces", {"body": body})["faces"]
                (normal,) = [
                    face["plane_normal"]
                    for face in faces
                    if face.get("exact") is True
                    and face.get("plane_normal") is not None
                    and abs(face["plane_normal"][0]) < 1e-7
                    and all(abs(v) > 1e-7 for v in face["plane_normal"][1:])
                ]
                length = math.hypot(2, 4)
                expected = (
                    [0, 2 / length, 4 / length]
                    if flip
                    else [0, 4 / length, 2 / length]
                )
                evidence[str(flip)] = {
                    "normal": normal, "expected": expected,
                    "params": params, "trace": backend.trace,
                }
                assert normal == pytest.approx(expected)
                (measured,) = fresh.measure()
                assert measured.closed
                assert measured.volume_mm3 == pytest.approx(59680)
                fresh.save(output / f"flip_{flip}.sc")
    finally:
        (output / "flip-top-side.json").write_text(json.dumps(evidence, indent=2))


def _normal(backend, body, distance, distance2):
    faces = _query(backend, "model.faces", {"body": body})["faces"]
    (normal,) = [
        face["plane_normal"]
        for face in faces
        if face.get("exact") is True
        and face.get("plane_normal") is not None
        and all(abs(v) > 1e-7 for v in face["plane_normal"][:2])
        and abs(face["plane_normal"][2]) < 1e-7
    ]
    length = math.hypot(distance, distance2)
    assert sorted(map(abs, normal[:2])) == pytest.approx(
        sorted([distance / length, distance2 / length])
    )
    return normal

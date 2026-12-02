"""Native fillet/chamfer feasibility on measured topology, not a Forge API."""

import json
import math
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Cylinder, ForgeError
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
@pytest.mark.parametrize("selector", ["vertical", "top", "hole"])
def test_edge_modifier(kind, selector):
    output, command = _runtime(f"edge_{kind}_{selector}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            seed = Box(80, 50, 15, name="Plate")
            if selector == "hole":
                seed = seed - Cylinder(d=12, h=30)
            (body,) = forge.execute(ModelIR((seed.to_ir(),))).created_bodies
            edges = _query(backend, "model.edges", {"body": body})["edges"]
            faces = _query(backend, "model.faces", {"body": body})["faces"]
            evidence.update(edges=edges, faces=faces)
            if selector == "vertical":
                chosen = [
                    e for e in edges
                    if e["start"] is not None and e["end"] is not None
                    and abs(e["end"][2] - e["start"][2]) > 14
                    and math.dist(e["start"][:2], e["end"][:2]) < 1e-6
                    and abs(e["length"] - 15) < 1e-6
                ]
                assert len(chosen) == 4
            elif selector == "top":
                chosen = [e for e in edges if abs(e["mid"][2] - 7.5) < 1e-6]
                assert len(chosen) == 4
            else:
                chosen = [
                    e for e in edges if abs(e["mid"][2] - 7.5) < 1e-6
                    and abs(e["length"] - 12 * math.pi) < 1e-5
                ]
                assert len(chosen) == 1
            evidence["selected"] = chosen
            _query(backend, "parameters.add", {"name": "edge_mm", "expression": 2, "unit": "mm"})
            params = {
                "body": body,
                "edges": [{"body": body, "index": e["index"]} for e in chosen],
                "tangent_chain": False,
                "radius" if kind == "fillet" else "distance": "edge_mm",
            }
            if kind == "fillet":
                params["fit"] = "exact"
            response = _query(backend, f"solid.{kind}", params)
            evidence["operation"] = response
            assert response["changed_bodies"] == [body]
            assert not response["created_bodies"]
            (measured,) = forge.measure()
            evidence["before"] = asdict(measured)
            assert measured.closed
            _volume(measured.volume_mm3, kind, selector, 2)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            changed = _query(reopened, "parameters.change", {"name": "edge_mm", "expression": 3})
            evidence["edit"] = changed
            assert changed["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed and edited.name == body
            assert edited.volume_mm3 < measured.volume_mm3
            _volume(edited.volume_mm3, kind, selector, 3)
            evidence["after"] = asdict(edited)
            evidence["edited_feature"] = _query(reopened, "timeline.inspect", {"feature": response["feature"]})
            fresh.save(output / "edited.sc")
        finally:
            (output / "evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def test_oversized_fillet_rejected():
    output, command = _runtime("edge_invalid_fillet")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        (body,) = forge.execute(ModelIR((Box(20, 10, 4).to_ir(),))).created_bodies
        (before,) = forge.measure()
        with pytest.raises(ForgeError):
            _query(backend, "solid.fillet", {
                "body": body, "edges": [[10, 5, 0]], "radius": 100, "fit": "exact",
            })
        (after,) = forge.measure()
        assert before.volume_mm3 == after.volume_mm3
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _volume(volume, kind, selector, radius):
    base = 80 * 50 * 15
    if selector == "vertical":
        removal = 4 * 15 * radius ** 2 * (1 - math.pi / 4 if kind == "fillet" else .5)
        assert volume == pytest.approx(base - removal)
    elif selector == "hole":
        base -= math.pi * 6 ** 2 * 15
        if kind == "chamfer":
            removal = math.pi * radius ** 2 * (6 + radius / 3)
            assert volume == pytest.approx(base - removal)
        else:
            assert 0 < volume < base
    else:
        assert 0 < volume < base

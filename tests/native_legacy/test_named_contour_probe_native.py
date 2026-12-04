"""Capture observed extrusion topology and native modifier replay for S41."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Direction, Parameter, Plane, Polygon2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("plane", [Plane.XY, Plane.XZ])
def test_named_contour_native_probe(plane):
    output, command = _runtime("named_contour_probe_" + plane.value)
    width = Parameter("width_mm", 60)
    v = -40 if plane is Plane.XZ else 40
    with Sketch("Named contour", plane=plane) as sketch:
        Polygon2D([("a", (0, 0)), ("b", (width, 0)), ("c", (width, v)), ("d", (0, v))])
    model = sketch.extrude(15, dir=Direction.BOTH)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        (name,) = result.created_bodies
        (sketch_id,) = result.created_sketches
        (feature_id,) = result.created_features
        edges = _query(backend, "model.edges", {"body": name})["edges"]
        faces = _query(backend, "model.faces", {"body": name})
        source = _query(backend, "sketch.inspect", {"sketch": sketch_id})
        history = _query(backend, "timeline.inspect", {"feature": feature_id})
        (output / "topology.json").write_text(
            json.dumps(
                {"edges": edges, "faces": faces, "sketch": source, "history": history},
                indent=2,
            )
        )
        expected = (
            {(60, 0, -7.5), (60, 0, 7.5)}
            if plane is Plane.XY
            else {(60, -7.5, 0), (60, 7.5, 0)}
        )
        selected = [
            edge
            for edge in edges
            if edge["start"] is not None
            and edge["end"] is not None
            and {tuple(round(v, 6) for v in edge[k]) for k in ("start", "end")}
            == expected
        ]
        (edge,) = selected
        assert edge["length"] == pytest.approx(15)
        response = _query(
            backend,
            "solid.fillet",
            {
                "body": name,
                "edges": [{"body": name, "index": edge["index"]}],
                "radius": 2,
                "fit": "exact",
                "tangent_chain": False,
            },
        )
        assert response["changed_bodies"] == [name]
        (body,) = forge.measure()
        removed_area = 4 * (1 - math.pi / 4)
        assert body.closed
        assert body.volume_mm3 == pytest.approx((60 * 40 - removed_area) * 15)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "width_mm", "expression": 80}
        )
        assert changed["errors"] == []
        (body,) = fresh.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx((80 * 40 - removed_area) * 15)
        forge_history = _query(
            reopened, "timeline.inspect", {"feature": response["feature"]}
        )
        (output / "edited-history.json").write_text(json.dumps(forge_history, indent=2))
        fresh.save(output / "edited.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))

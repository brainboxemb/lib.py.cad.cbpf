"""Consumer-driven topology evidence; no public selector or IR change."""

import json
import math
from itertools import combinations

import pytest
from test_parameters_native import _query, _runtime

from forge import Axis, Box, Cylinder
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


_NORMALS = [
    (1, 0, 0), (-1, 0, 0),
    (0, 1, 0), (0, -1, 0),
    (0, 0, 1), (0, 0, -1),
]
_PAIRS = [
    (a, b) for a, b in combinations(_NORMALS, 2)
    if sum(x * y for x, y in zip(a, b)) == 0
]


@pytest.mark.parametrize("a,b", _PAIRS)
def test_native_cardinal_pair(a, b):
    """Prove all twelve pairs by observed endpoints and single-edge removal."""
    key = "_".join(str(v) for v in (*a, *b))
    output, command = _runtime("edge_pair_" + key)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        body, edges, faces = _create(forge, backend, Box(80, 50, 15))
        chosen = _pair(edges, faces, a, b)
        half = (40, 25, 7.5)
        for normal in (a, b):
            axis = next(i for i, v in enumerate(normal) if v)
            for point in (chosen["start"], chosen["end"]):
                assert point[axis] == pytest.approx(normal[axis] * half[axis])
        free_axis = next(i for i in range(3) if not a[i] and not b[i])
        length = 2 * half[free_axis]
        assert chosen["length"] == pytest.approx(length)
        (before,) = forge.measure()
        _modify(backend, body, [chosen], "fillet")
        (after,) = forge.measure()
        assert after.closed
        assert after.volume_mm3 == pytest.approx(
            before.volume_mm3 - length * (1 - math.pi / 4)
        )
        _evidence(output, backend, edges, faces, [chosen])
        forge.save(output / "model.sc")


@pytest.mark.parametrize("rotated", [False, True])
def test_native_box_edge_groups(rotated):
    """Verify group cardinality in owner axes, including a rotated receiver."""
    output, command = _runtime(f"edge_groups_rotated_{rotated}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        seed = Box(80, 50, 15)
        if rotated:
            seed = seed.rotate(Axis.X, 90)
        body, edges, faces = _create(forge, backend, seed)
        genuine = [e for e in edges if len(_adjacent(e)) == 2]
        assert len(genuine) == 12
        groups = {
            axis: [e for e in genuine if _parallel(e, axis)]
            for axis in range(3)
        }
        assert all(len(group) == 4 for group in groups.values())
        horizontal = groups[0] + groups[1]
        assert len(horizontal) == 8
        assert all(
            e["length"] == pytest.approx(50 if rotated else 15)
            for e in groups[2]
        )
        (before,) = forge.measure()
        _modify(backend, body, genuine, "chamfer")
        (after,) = forge.measure()
        assert after.closed and 0 < after.volume_mm3 < before.volume_mm3
        _evidence(output, backend, edges, faces, genuine)
        forge.save(output / "model.sc")


def test_native_horizontal_cylinder_rims():
    """Circular rims are horizontal; the cylinder seam is not a real edge."""
    output, command = _runtime("edge_horizontal_cylinder")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        body, edges, faces = _create(forge, backend, Cylinder(d=20, h=15))
        cap_names = {
            _face(faces, normal)["name"] for normal in [(0, 0, 1), (0, 0, -1)]
        }
        genuine = [e for e in edges if len(_adjacent(e)) == 2]
        rims = [e for e in genuine if _adjacent(e) & cap_names]
        assert len(rims) == 2
        assert {e["index"] for e in genuine} == {e["index"] for e in rims}
        assert not [e for e in genuine if _parallel(e, 2)]
        (before,) = forge.measure()
        _modify(backend, body, rims, "chamfer")
        (after,) = forge.measure()
        assert after.closed
        assert after.volume_mm3 == pytest.approx(
            before.volume_mm3 - 2 * math.pi * (10 - 1 / 3)
        )
        _evidence(output, backend, edges, faces, rims)
        forge.save(output / "model.sc")


def test_native_horizontal_drilled_plate():
    """Horizontal edges include both interior rims and exterior straight edges."""
    output, command = _runtime("edge_horizontal_drilled_plate")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        seed = Box(80, 50, 15) - Cylinder(d=12, h=30)
        body, edges, faces = _create(forge, backend, seed)
        caps = {
            _face(faces, normal)["name"] for normal in [(0, 0, 1), (0, 0, -1)]
        }
        genuine = [e for e in edges if len(_adjacent(e)) == 2]
        horizontal = [e for e in genuine if _adjacent(e) & caps]
        vertical = [e for e in genuine if _parallel(e, 2)]
        assert len(horizontal) == 10
        assert len(vertical) == 4
        assert len(genuine) == 14
        assert not {e["index"] for e in horizontal} & {e["index"] for e in vertical}
        (before,) = forge.measure()
        _modify(backend, body, horizontal, "chamfer")
        (after,) = forge.measure()
        assert after.closed and 0 < after.volume_mm3 < before.volume_mm3
        _evidence(output, backend, edges, faces, horizontal)
        forge.save(output / "model.sc")


def _create(forge, backend, seed):
    (body,) = forge.execute(ModelIR((seed.to_ir(),))).created_bodies
    edges = _query(backend, "model.edges", {"body": body})["edges"]
    faces = _query(backend, "model.faces", {"body": body})["faces"]
    return body, edges, faces


def _face(faces, normal):
    (face,) = [
        f for f in faces if f.get("exact") is True
        and f.get("plane_normal") is not None
        and math.dist(f["plane_normal"], normal) < 1e-7
    ]
    return face


def _adjacent(edge):
    return set(edge["name"].split("|"))


def _pair(edges, faces, a, b):
    names = {_face(faces, a)["name"], _face(faces, b)["name"]}
    (edge,) = [e for e in edges if _adjacent(e) == names]
    return edge


def _parallel(edge, axis):
    start, end = edge.get("start"), edge.get("end")
    if start is None or end is None:
        return False
    delta = [y - x for x, y in zip(start, end)]
    return (
        abs(delta[axis]) > 1e-7
        and all(abs(v) < 1e-7 for i, v in enumerate(delta) if i != axis)
        and math.isclose(edge["length"], abs(delta[axis]), abs_tol=1e-7)
    )


def _modify(backend, body, edges, kind):
    params = {
        "body": body,
        "edges": [{"body": body, "index": e["index"]} for e in edges],
        "tangent_chain": False,
        "radius" if kind == "fillet" else "distance": 1,
    }
    if kind == "fillet":
        params["fit"] = "exact"
    result = _query(backend, f"solid.{kind}", params)
    assert result["changed_bodies"] == [body]
    assert not result["created_bodies"]


def _evidence(output, backend, edges, faces, selected):
    (output / "topology.json").write_text(json.dumps({
        "edges": edges, "faces": faces, "selected": selected,
    }, indent=2))
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

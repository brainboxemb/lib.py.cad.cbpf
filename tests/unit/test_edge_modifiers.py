"""Legacy mixed edge resolution and modifier translation witnesses."""

import pytest

from cbpf import FRONT, LEFT, Anchor, Axis, Box, Edges, Faces, ForgeError
from cbpf.backend.solidcraft.edges import select_edges


def test_select_edges_excludes_seams_and_includes_hole_rim():
    faces = [
        {"name": "top", "exact": True, "plane_normal": [0, 0, 1]},
        {"name": "x", "exact": True, "plane_normal": [1, 0, 0]},
        {"name": "y", "exact": True, "plane_normal": [0, 1, 0]},
        {"name": "hole", "exact": True, "plane_normal": None},
    ]
    edges = [
        {
            "index": 5,
            "name": "x|y",
            "start": [1, 1, 0],
            "end": [1, 1, 10],
            "length": 10,
        },
        {
            "index": 6,
            "name": "hole",
            "start": [0, 0, 0],
            "end": [0, 0, 10],
            "length": 10,
        },
        {"index": 7, "name": "top|hole"},
        {"index": 8, "name": "top|x"},
    ]
    assert select_edges(Edges.VERTICAL, edges, faces) == (5,)
    assert select_edges(Edges.from_faces(Faces.TOP), edges, faces) == (7, 8)
    with pytest.raises(ForgeError):
        select_edges(Edges.from_faces(Faces.BOTTOM), edges, faces)


def test_group_selection_with_curved_adjacency():
    faces = [
        {"name": "top", "exact": True, "plane_normal": [0, 0, 1]},
        {"name": "x", "exact": True, "plane_normal": [1, 0, 0]},
        {"name": "y", "exact": True, "plane_normal": [0, 1, 0]},
        {"name": "hole", "exact": True, "plane_normal": None},
    ]
    edges = [
        {
            "index": 1,
            "name": "x|hole",
            "start": [1, 1, 0],
            "end": [1, 1, 10],
            "length": 10,
        },
        {
            "index": 2,
            "name": "hole",
            "start": [0, 0, 0],
            "end": [0, 0, 10],
            "length": 10,
        },
        {"index": 3, "name": "top|hole"},
        {
            "index": 4,
            "name": "top|y",
            "start": [0, 1, 10],
            "end": [5, 1, 10],
            "length": 5,
        },
        {
            "index": 5,
            "name": "x|y",
            "start": [1, 1, 0],
            "end": [1, 1, 10],
            "length": 10,
        },
    ]
    assert select_edges(Edges.VERTICAL, edges, faces) == (1, 5)
    assert select_edges(Edges.parallel(Axis.Z), edges, faces) == (1, 5)
    assert select_edges(Edges.parallel(Axis.X), edges, faces) == (4,)
    assert select_edges(Edges.HORIZONTAL, edges, faces) == (3, 4)
    assert select_edges(Edges.ALL, edges, faces) == (1, 3, 4, 5)
    assert select_edges(
        Edges.from_anchor(Anchor.RIGHT + Anchor.BACK), edges, faces
    ) == (5,)


def test_unqualified_native_flip_is_rejected_before_geometry_plan():
    from cbpf.backend.solidcraft.translators import ShapeTranslator
    from cbpf.ir.model import ModelIR

    model = Box(80, 50, 15).chamfer(2, distance2=4, flip=True, edges=FRONT + LEFT)
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


def test_group_selects_union_without_dropping_invalid_member():
    faces = [
        {"name": "top", "exact": True, "plane_normal": [0, 0, 1]},
        {"name": "x", "exact": True, "plane_normal": [1, 0, 0]},
        {"name": "y", "exact": True, "plane_normal": [0, 1, 0]},
    ]
    edges = [
        {"index": 1, "name": "top|x"},
        {"index": 2, "name": "top|y"},
    ]
    top = Edges.from_faces(Faces.TOP)
    right = Edges.from_faces(Faces.RIGHT)
    assert select_edges(right + top + right, edges, faces) == (1, 2)
    with pytest.raises(ForgeError):
        select_edges(top + Edges.from_faces(Faces.BOTTOM), edges, faces)


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
@pytest.mark.parametrize("chain", [False, True])
def test_tangent_chain_intent_and_native_command(kind, chain):
    from cbpf.backend.solidcraft.translators import ShapeTranslator
    from cbpf.ir.model import ModelIR

    body = Box(80, 50, 15)
    shape = getattr(body, kind)(1, tangent_chain=chain)
    ir = shape.to_ir()
    assert ir.geometry.tangent_chain is chain
    assert ir.to_dict()["geometry"].get("tangent_chain", False) is chain
    command = ShapeTranslator().translate(ModelIR((ir,)))[-1].command
    bound = command.bind("Body", None).bind_edges((1,))
    assert bound.to_dict()["params"]["tangent_chain"] is chain

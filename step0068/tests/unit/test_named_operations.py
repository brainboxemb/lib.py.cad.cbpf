"""Named operations are neutral history, not native topology or cut patterns."""

import pytest

from forge import FRONT, RIGHT, Box, Edges, Faces, ForgeError
from forge.backend.solidcraft.edges import generated_faces, select_operation_edges
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR


def test_operation_labels_and_plan_bind_exact_receiver():
    body = Box(60, 40, 24, name="Plate").chamfer(
        4, edges=FRONT + RIGHT, name="outer"
    )
    selector = Edges.from_operation("outer", faces=(Faces.TOP,))
    model = body.chamfer(0.5, edges=selector + selector, name="cap")
    ir = model.to_ir()
    assert ir.name == "Plate"
    assert ir.operation_name == "cap"
    assert ir.feature_name is None
    assert ir.cut_history() == ()
    assert ir.to_dict()["operation_name"] == "cap"
    assert ir.geometry.source.operation_name == "outer"
    plan = ShapeTranslator().translate(ModelIR((ir,)))
    assert plan[-1].operation_sources == (1, 1)
    assert plan[1].command.name == "outer"
    assert plan[1].named_feature is None


@pytest.mark.parametrize("name", ["", " ", " padded", 5])
def test_invalid_operation_name(name):
    with pytest.raises(ForgeError):
        Box(60, 40, 24).chamfer(4, name=name)
    with pytest.raises(ForgeError):
        Edges.from_operation(name)


def test_wrong_history_and_duplicate_labels_fail_before_backend():
    source = Box(60, 40, 24).chamfer(4, name="outer")
    with pytest.raises(ForgeError, match="Duplicate operation"):
        source.fillet(1, name="outer")
    with pytest.raises(ForgeError, match="receiver history"):
        Box(60, 40, 24).fillet(1, edges=Edges.from_operation("outer"))
    with pytest.raises(ForgeError, match="receiver history"):
        source.copy().fillet(1, edges=Edges.from_operation("outer"))
    with pytest.raises(ForgeError):
        Edges.from_operation("outer", faces=(Faces.TOP, Faces.TOP))


def _face(name, normal=None, exact=True):
    return {"name": name, "plane_normal": normal, "exact": exact}


def test_generated_operation_edges_are_current_not_cached_indices():
    before = [_face("a"), _face("b"), _face("cap", [0, 0, 1])]
    blend = "F12:blend(a|b)"
    current = before + [_face(blend), _face("F123:unrelated")]
    generated = generated_faces(before, current, 12)
    assert generated == {blend}
    edges = [
        {"index": 41, "name": f"a|{blend}"},
        {"index": 52, "name": f"{blend}|b"},
        {"index": 63, "name": f"cap|{blend}~1"},
        {"index": 74, "name": "cap|F123:unrelated"},
    ]
    assert select_operation_edges(
        Edges.from_operation("outer"), generated, edges, current
    ) == (41, 52, 63)
    assert select_operation_edges(
        Edges.from_operation("outer", faces=(Faces.TOP,)), generated, edges, current
    ) == (63,)
    with pytest.raises(ForgeError):
        select_operation_edges(
            Edges.from_operation("outer", faces=(Faces.BOTTOM,)),
            generated,
            edges,
            current,
        )
    with pytest.raises(ForgeError):
        select_operation_edges(
            Edges.from_operation("outer"), generated, edges, before
        )


def test_operation_filter_requires_each_face_and_exact_lineage():
    blend = "F1:blend(a|b)"
    faces = [_face(blend), _face("top", [0, 0, 1]), _face("bottom", [0, 0, -1])]
    edges = [{"index": 2, "name": f"{blend}|top"}]
    selection = Edges.from_operation("edge", faces=(Faces.TOP, Faces.BOTTOM))
    with pytest.raises(ForgeError):
        select_operation_edges(selection, frozenset({blend}), edges, faces)
    with pytest.raises(ForgeError):
        select_operation_edges(
            Edges.from_operation("edge"),
            frozenset({blend}),
            edges,
            [_face(blend, exact=False), *faces[1:]],
        )

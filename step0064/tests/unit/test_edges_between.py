import pytest

from forge import Edges, ForgeError, Polygon2D
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    ("names", "vertex"),
    [(("a", "b"), "b"), (("b", "a"), "b"), (("d", "a"), "a")],
)
def test_between_preserves_named_intent_and_reuses_vertex_binding(names, vertex):
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    model = body.fillet(2, edges=Edges.between(*names)).to_ir()
    assert model.geometry.edges.to_dict()["kind"] == "between"
    assert model.geometry.edges.to_dict()["names"] == list(names)
    plan = ShapeTranslator().translate(ModelIR((model,)))
    (pick,) = plan[-1].named_picks
    assert pick.name == vertex
    assert pick.kind == "vertex"


@pytest.mark.parametrize("names", [("a", "c"), ("a", "missing"), ("a", "*")])
def test_between_requires_actual_authored_adjacency(names):
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    model = body.fillet(2, edges=Edges.between(*names)).to_ir()
    with pytest.raises(ForgeError, match="sharing one authored vertex"):
        ShapeTranslator().translate(ModelIR((model,)))


@pytest.mark.parametrize("names", [("a", "a"), ("a", ""), ("a", 3)])
def test_between_requires_two_distinct_exact_names(names):
    with pytest.raises(ForgeError):
        Edges.between(*names)


def test_between_does_not_invent_removed_rounded_vertex():
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0, 3)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    model = body.fillet(2, edges=Edges.between("a", "b")).to_ir()
    with pytest.raises(ForgeError):
        ShapeTranslator().translate(ModelIR((model,)))

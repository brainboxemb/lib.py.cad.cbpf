import pytest

from cbpf import ArcTo, Close, Edges, ForgeError, LineTo, Path2D, Polygon2D, Start
from cbpf.backend.solidcraft.named_edges import plan_named_member
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.ir.model import ModelIR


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


def test_between_does_not_invent_removed_rounded_vertex():
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0, 3)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    model = body.fillet(2, edges=Edges.between("a", "b")).to_ir()
    with pytest.raises(ForgeError):
        ShapeTranslator().translate(ModelIR((model,)))


@pytest.mark.parametrize(
    ("selector", "pair", "vertex"),
    [
        (Edges.at_start("a"), ("d", "a"), "a"),
        (Edges.at_end("a"), ("a", "b"), "b"),
        (Edges.at_end("d"), ("d", "a"), "a"),
        (Edges.at_start("c"), ("b", "c"), "c"),
    ],
)
def test_endpoint_matches_shared_vertex(selector, pair, vertex):
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    intent = body.fillet(2, edges=selector).to_ir()
    plan = ShapeTranslator().translate(ModelIR((intent,)))
    reference = body.fillet(2, edges=Edges.between(*pair)).to_ir()
    expected = ShapeTranslator().translate(ModelIR((reference,)))
    assert plan[-1].named_picks == expected[-1].named_picks
    assert plan[-1].named_picks[0].name == vertex
    assert intent.geometry.edges.kind == selector.kind


def test_endpoint_composition_retains_members_and_deduplicates_provenance():
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    first = Edges.at_start("a")
    combined = first + Edges.at_end("d") + Edges.between("b", "c")
    intent = body.chamfer(1, edges=combined).to_ir()
    assert first.kind == "at_start"
    assert intent.geometry.edges.to_dict()["members"] == [
        member.to_dict() for member in combined.members
    ]
    plan = ShapeTranslator().translate(ModelIR((intent,)))
    assert len(plan[-1].named_groups) == 3
    assert len(plan[-1].named_picks) == 2


@pytest.mark.parametrize("selector", [Edges.at_start("missing"), Edges.at_end("*")])
def test_missing_endpoint_is_not_guessed(selector):
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    intent = body.fillet(2, edges=selector).to_ir()
    with pytest.raises(ForgeError, match="exact authored segment"):
        ShapeTranslator().translate(ModelIR((intent,)))


def test_endpoint_does_not_invent_removed_rounded_vertex():
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0, 3)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    intent = body.fillet(2, edges=Edges.at_end("a")).to_ir()
    with pytest.raises(ForgeError):
        ShapeTranslator().translate(ModelIR((intent,)))


def test_reversed_segment_traversal():
    body = Path2D(
        [
            Start(0, 0),
            LineTo(0, 40, name="left"),
            LineTo(60, 40, name="top"),
            LineTo(60, 0, name="right"),
            Close(name="bottom"),
        ]
    ).extrude(15)
    first = body.chamfer(1, edges=Edges.at_start("right")).to_ir()
    second = body.chamfer(1, edges=Edges.between("top", "right")).to_ir()
    a = ShapeTranslator().translate(ModelIR((first,)))[-1].named_picks
    b = ShapeTranslator().translate(ModelIR((second,)))[-1].named_picks
    assert a == b


def test_arc_endpoint_retains_sharp_vertex():
    body = Path2D(
        [
            Start(0, 0),
            LineTo(30, 0, name="base"),
            ArcTo(through=(35, 10), end=(30, 20), name="curve"),
            LineTo(0, 20, name="top"),
            Close(name="left"),
        ]
    ).extrude(15)
    a = body.fillet(1, edges=Edges.at_end("curve")).to_ir()
    b = body.fillet(1, edges=Edges.at_start("top")).to_ir()
    assert (
        ShapeTranslator().translate(ModelIR((a,)))[-1].named_picks
        == ShapeTranslator().translate(ModelIR((b,)))[-1].named_picks
    )


@pytest.mark.parametrize("names", [("bevel", "a"), ("a", "bevel")])
def test_between_operation_and_profile_keeps_exact_receiver_provenance(names):
    """Given: A named operation and an original profile side.
    When: Plan the same mixed selector in both operand orders.
    Then: Resolve the original section once and preserve both cap picks.
    """
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    original = body.to_ir().geometry
    body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
    translated = []

    def translate(intent):
        translated.append(intent)
        return ExtrudeTranslator().translate(intent)

    picks, operations = plan_named_member(
        body.to_ir(), Edges.between(*names), (0, 0, 0), translate
    )
    assert len(translated) == 1 and translated[0] is original
    assert operations == ("bevel",)
    assert tuple(pick.extent for pick in picks) == (0, 15)
    model = body.chamfer(0.5, edges=Edges.between(*names)).to_ir()
    plan = ShapeTranslator().translate(ModelIR((model,)))
    step = plan[-1]
    expected = (1, "a") if names[0] == "bevel" else ("a", 1)
    assert step.face_pairs == (expected,)
    assert step.named_source == 0
    assert step.named_picks == picks
    assert len(step.named_picks) == 2
    assert all(pick.kind == "profile" and pick.name == "a" for pick in step.named_picks)


def test_between_two_named_operations_and_reject_collision():
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    first = body.chamfer(2, edges=Edges.between("a", "b"), name="first")
    second = first.chamfer(2, edges=Edges.between("b", "c"), name="second")
    plan = ShapeTranslator().translate(
        ModelIR((second.chamfer(0.5, edges=Edges.between("first", "second")).to_ir(),))
    )
    assert plan[-1].face_pairs == ((1, 2),)
    assert not plan[-1].named_picks
    collided = body.chamfer(2, edges=Edges.between("a", "b"), name="a")
    with pytest.raises(ForgeError, match="names collide"):
        ShapeTranslator().translate(
            ModelIR((collided.chamfer(0.5, edges=Edges.between("a", "c")).to_ir(),))
        )
    with pytest.raises(ForgeError, match="exact profile face"):
        ShapeTranslator().translate(
            ModelIR(
                (first.chamfer(0.5, edges=Edges.between("first", "missing")).to_ir(),)
            )
        )

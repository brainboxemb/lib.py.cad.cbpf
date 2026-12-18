"""Named operations are neutral history, not native topology or cut patterns."""

import pytest

from cbpf import FRONT, RIGHT, Box, Edges, Faces, ForgeError, Hole, Polygon2D, feature
from cbpf.backend.solidcraft.edges import (
    generated_faces,
    select_operation_edges,
    select_provenance_edges,
)
from cbpf.backend.solidcraft.named_edges import ObservedPick, ProfilePick, profile_faces
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.ir.model import ModelIR
from cbpf.ir.operations.history import is_material_application


def test_operation_labels_and_plan_bind_exact_receiver():
    body = Box(60, 40, 24, name="Plate").chamfer(4, edges=FRONT + RIGHT, name="outer")
    selector = Edges.from_operation("outer", faces=(Faces.TOP,))
    model = body.chamfer(0.5, edges=selector + selector, name="cap")
    ir = model.to_ir()
    assert ir.name == "Plate"
    assert ir.operation_name == "cap"
    assert ir.feature_name is None
    assert not any(is_material_application(node) for node in ir.operations.snapshots())
    assert ir.to_dict()["operation_name"] == "cap"
    assert ir.geometry.source.operation_name == "outer"
    plan = ShapeTranslator().translate(ModelIR((ir,)))
    assert plan[-1].operation_sources == (1, 1)
    assert plan[1].command.name == "outer"
    assert plan[1].named_feature is None
    assert ir.named_operations()[1][1] is body.to_ir()
    assert plan[1].authored_result is body.to_ir()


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
        select_operation_edges(Edges.from_operation("outer"), generated, edges, before)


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


def test_profile_face_from_two_exact_cap_observations():
    a = ProfilePick("inner", "profile", "inner", "", -10)
    b = ProfilePick("inner", "profile", "inner", "", 10)
    origin = (0, 0, 0)
    observed = {
        a: ObservedPick("inner", origin, origin, adjacency=frozenset({"side", "cap1"})),
        b: ObservedPick("inner", origin, origin, adjacency=frozenset({"side", "cap2"})),
    }
    assert profile_faces("inner", observed) == {"side"}
    with pytest.raises(ForgeError, match="Missing exact cap"):
        profile_faces("inner", {a: observed[a]})
    with pytest.raises(ForgeError, match="one exact side"):
        profile_faces("inner", {a: observed[a], b: observed[a]})


def test_provenance_pair_selects_actual_shared_edges_and_rejects_stale_faces():
    faces = [_face(n) for n in ("inside", "other", "F2:a", "F2:b", "cap")]
    edges = [
        {"index": 9, "name": "inside|F2:a"},
        {"index": 3, "name": "F2:b|inside"},
        {"index": 8, "name": "other|F2:a"},
        {"index": 7, "name": "inside|cap"},
    ]
    first, second = frozenset({"F2:a", "F2:b"}), frozenset({"inside"})
    assert select_provenance_edges(first, second, edges, faces) == (9, 3)
    assert select_provenance_edges(second, first, edges, faces) == (9, 3)
    with pytest.raises(ForgeError, match="stale"):
        select_provenance_edges(first, second, edges, faces[:-2])
    with pytest.raises(ForgeError, match="No shared"):
        select_provenance_edges(first, frozenset({"cap"}), edges, faces)
    with pytest.raises(ForgeError, match="overlapping"):
        select_provenance_edges(first, first, edges, faces)
    with pytest.raises(ForgeError, match="stale"):
        select_provenance_edges(
            first, second, edges, [_face("inside", exact=False), *faces[1:]]
        )


@pytest.mark.parametrize(
    "sides, expected", [("both", (0, 15)), ("top", (15,)), ("bottom", (0,))]
)
def test_named_profile_single_extent_preserves_solid_contract(sides, expected):
    """Given: A positive 15 mm extrusion with a named profile edge.
    When: Select both or one original extent.
    Then: Plan exactly the requested extents without changing the default.
    """
    body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))]).extrude(15)
    model = body.chamfer(1, edges=Edges.from_profile("a", sides=sides))
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert tuple(pick.extent for pick in plan[-1].named_picks) == expected


def test_named_hole_cap_binds_the_exact_prior_cut():
    """Given: A named hole followed by an unrelated hole on one plate.
    When: Select only the top boundary of the named hole.
    Then: Bind the first hole's plan index, not the last cut or the plate.
    """
    base = Box(80, 60, 10)
    with feature("Bore"):
        plate = base + Hole(d=8).on(base.top, x=-15)
    plate = plate + Hole(d=6).on(plate.top, x=15)
    model = plate.chamfer(0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,)))
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert plan[-1].operation_sources == (1,)
    assert plan[1].named_feature == "Bore"
    assert plan[2].named_feature is None
    assert plate.to_ir().named_operations()[0][1] is plan[1].authored_result


def test_suppressed_and_ambiguous_named_holes_are_rejected():
    """Given: A suppressed hole and a plate with two equally named holes.
    When: Select a rim by either unavailable or ambiguous name.
    Then: Reject the selector before backend execution.
    """
    base = Box(80, 60, 10)
    selector = Edges.from_operation("Bore", faces=(Faces.TOP,))
    with feature("Bore", suppressed=True):
        suppressed = base + Hole(d=8).on(base.top)
    with pytest.raises(ForgeError, match="receiver history"):
        suppressed.chamfer(0.5, edges=selector)
    with feature("Bore"):
        first = base + Hole(d=8).on(base.top, x=-15)
    with feature("Bore"):
        second = first + Hole(d=6).on(first.top, x=15)
    with pytest.raises(ForgeError, match="receiver history"):
        second.chamfer(0.5, edges=selector)


def test_named_hole_remains_addressable_across_feature_pattern_only():
    """Given: A named hole repeated as a feature or copied as a body.
    When: Select the original hole's top rim after each pattern.
    Then: Bind the original cut for a feature pattern and reject a body pattern.
    """
    base = Box(80, 60, 10)
    hole = Hole(d=8).on(base.top, x=-15)
    with feature("Bore"):
        plate = base + hole
    selector = Edges.from_operation("Bore", faces=(Faces.TOP,))
    grid = plate.linear_pattern(hole, count=2, spacing=30)
    model = grid.chamfer(0.5, edges=selector)
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert plan[-1].operation_sources == (1,)
    assert plan[1].named_feature == "Bore"
    body_pattern = plate.linear_pattern(count=2, spacing=100)
    with pytest.raises(ForgeError, match="receiver history"):
        body_pattern.chamfer(0.5, edges=selector)

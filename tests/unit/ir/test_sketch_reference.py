"""Verify the neutral sketch relationship reference contract."""

from dataclasses import FrozenInstanceError, dataclass, replace

import pytest

from cbpf.ir.operations.profile import Boolean2DIR, Move2DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.ellipse import Ellipse2DIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.primitives2d.profile import Entity2DIR
from cbpf.ir.primitives2d.rectangle import Rectangle2DIR
from cbpf.ir.scalar import LiteralIR, ScalarIR, scalar_value
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_reference import (
    SketchReferenceIR,
    endpoint_reference,
    resolve_sketch_reference,
    sketch_reference,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


def _path():
    return PathIR(
        (
            PathVertexIR((0, 0), "a"),
            PathVertexIR((10, 0), "b"),
            PathVertexIR((10, 10), "c"),
            PathVertexIR((0, 10), "d"),
        ),
        (
            LineSegmentIR("floor"),
            ArcThroughSegmentIR("round", (15, 5)),
            LineSegmentIR("top"),
            LineSegmentIR("side"),
        ),
    )


@pytest.mark.verifies("VER-SKREF-IDENTITY", id="TEST-SKREF-IDENTITY")
def test_independent_equal_entities():
    """Given: Equal contours with the same names in one sketch.
    When: Bind a curve and center from each exact source.
    Then: The owner-local references distinguish them without coordinates.
    """
    first, second = _path(), _path()
    sketch = SketchIR("Profile", Plane.XY, (first, second))
    assert first == second and first is not second
    a = sketch_reference(sketch, first, "center", "round")
    b = sketch_reference(sketch, second, "center", "round")
    assert a.to_dict() == {"kind": "center", "entity": 0, "member": 1}
    assert b.to_dict() == {"kind": "center", "entity": 1, "member": 1}
    assert resolve_sketch_reference(sketch, a) is first
    assert resolve_sketch_reference(sketch, b) is second
    assert a != b
    with pytest.raises(FrozenInstanceError):
        setattr(a, "member", 2)


@pytest.mark.verifies("VER-SKREF-IDENTITY", id="TEST-SKREF-FOREIGN")
def test_foreign_and_ambiguous_sources():
    """Given: A foreign equal contour and an ambiguously reused source.
    When: Encode a reference from either source.
    Then: Refuse both without changing sketch intent.
    """
    first, foreign = _path(), _path()
    for sketch, selected in (
        (SketchIR("Same", Plane.XY, (first,)), foreign),
        (SketchIR("Same", Plane.XY, (first, first)), first),
    ):
        before = sketch.to_dict()
        with pytest.raises(ForgeError, match="exactly one owned"):
            sketch_reference(sketch, selected, "curve", "floor")
        assert sketch.to_dict() == before


@pytest.mark.parametrize("index,following", [(0, 1), (1, 2), (2, 3), (3, 0)])
@pytest.mark.verifies("VER-SKREF-CONNECTIVITY", id="TEST-SKREF-CLOSED")
def test_closed_endpoints_share_vertex(index, following):
    """Given: A connected mixed line/arc contour.
    When: Select adjacent curve endpoints, including the closing seam.
    Then: Both addresses are the same authored vertex.
    """
    path = _path()
    sketch = SketchIR("Profile", Plane.XY, (path,))
    curve = sketch_reference(sketch, path, "curve", index)
    next_curve = sketch_reference(sketch, path, "curve", following)
    end = endpoint_reference(sketch, curve, end=True)
    start = endpoint_reference(sketch, next_curve, end=False)
    assert end == start == SketchReferenceIR("vertex", 0, following)
    assert end == sketch_reference(
        sketch, path, "vertex", path.vertices[following].name
    )


@pytest.mark.verifies("VER-SKREF-CONNECTIVITY", id="TEST-SKREF-OPEN")
def test_open_chain_terminal_and_arc_center():
    """Given: An open line followed by a tangent arc.
    When: Resolve shared and terminal points and the arc center.
    Then: The terminal point does not wrap and the center is distinct.
    """
    chain = PathIR(
        (
            PathVertexIR((0, 0)),
            PathVertexIR((10, 0)),
            PathVertexIR((15, 5)),
        ),
        (LineSegmentIR("lead"), TangentArcSegmentIR("round")),
        closed=False,
    )
    sketch = SketchIR("Chain", Plane.XZ, (chain,))
    a = sketch_reference(sketch, chain, "curve", "lead")
    b = sketch_reference(sketch, chain, "curve", "round")
    assert a.to_dict() == {"kind": "curve", "entity": 0, "member": 0}
    assert endpoint_reference(sketch, a, end=True) == endpoint_reference(
        sketch, b, end=False
    )
    assert endpoint_reference(sketch, b, end=True).to_dict() == {
        "kind": "vertex",
        "entity": 0,
        "member": 2,
    }
    assert sketch_reference(sketch, chain, "center", 1) == SketchReferenceIR(
        "center", 0, 1
    )
    assert resolve_sketch_reference(sketch, b) is chain


@pytest.mark.parametrize("kind", ["origin", "axis_x", "axis_y"])
@pytest.mark.verifies("VER-SKREF-DATUM", id="TEST-SKREF-DATUM")
def test_sketch_local_datums(kind):
    """Given: A translated and rotated sketch.
    When: Reference its origin or either principal axis.
    Then: The address contains no curve or world-coordinate identity.
    """
    sketch = SketchIR("Frame", Plane.XZ, (), origin=(3, 4, 5), rotation=(0, 0, 30))
    ref = sketch_reference(sketch, None, kind)
    assert ref.to_dict() == {"kind": kind}
    assert resolve_sketch_reference(sketch, ref) is None


@pytest.mark.parametrize("source", [Circle2DIR(10), Ellipse2DIR(20, 10)])
@pytest.mark.verifies("VER-SKREF-IDENTITY", id="TEST-SKREF-ROUND")
def test_whole_round_curve_and_center(source):
    """Given: A circle or ellipse without authored segment indices.
    When: Bind the curve and its center.
    Then: The distinct references resolve the same exact entity.
    """
    sketch = SketchIR("Round", Plane.XY, (source,))
    assert sketch_reference(sketch, source, "curve").to_dict() == {
        "kind": "curve",
        "entity": 0,
    }
    center = sketch_reference(sketch, source, "center")
    assert center.to_dict() == {"kind": "center", "entity": 0}
    assert resolve_sketch_reference(sketch, center) is source
    with pytest.raises(ForgeError):
        endpoint_reference(sketch, sketch_reference(sketch, source, "curve"), end=True)


@pytest.mark.verifies("VER-SKREF-INVALID", id="TEST-SKREF-ROUNDED")
def test_generated_fillet_is_not_an_authored_segment():
    """Given: A contour with a rounded theoretical corner.
    When: Bind the adjacent line and request the removed corner point.
    Then: Use authored line indices and refuse the virtual vertex.
    """
    path = _path()
    path = replace(
        path, vertices=(replace(path.vertices[0], radius=1), *path.vertices[1:])
    )
    sketch = SketchIR("Rounded", Plane.XY, (path,))
    assert path.segment_names() == ("fillet_a", "floor", "round", "top", "side")
    floor = sketch_reference(sketch, path, "curve", "floor")
    assert floor.member == 0
    with pytest.raises(ForgeError, match="Unknown authored"):
        sketch_reference(sketch, path, "curve", "fillet_a")
    with pytest.raises(ForgeError, match="rounded theoretical"):
        endpoint_reference(sketch, floor, end=False)
    with pytest.raises(ForgeError, match="rounded theoretical"):
        sketch_reference(sketch, path, "vertex", "a")


@pytest.mark.parametrize(
    "kind,entity,member",
    [
        ("other", 0, 0),
        ("curve", -1, 0),
        ("curve", True, 0),
        ("curve", 0, -1),
        ("curve", 0, False),
        ("axis_x", 0, None),
        ("origin", None, 0),
    ],
)
@pytest.mark.verifies("VER-SKREF-INVALID", id="TEST-SKREF-MALFORMED")
def test_malformed_reference(kind, entity, member):
    """Given: Invalid kinds, negative or boolean indices, or indexed datums.
    When: Construct the neutral reference.
    Then: Reject the malformed relative address.
    """
    with pytest.raises(ForgeError) as caught:
        SketchReferenceIR(kind, entity, member)
    assert caught.value.code == "INVALID_SKETCH_REFERENCE"


@pytest.mark.parametrize(
    "reference",
    [
        SketchReferenceIR("curve", 3, 0),
        SketchReferenceIR("curve", None, 0),
        SketchReferenceIR("curve", 0),
        SketchReferenceIR("curve", 0, 4),
        SketchReferenceIR("vertex", 0, 4),
        SketchReferenceIR("center", 0, 0),
        SketchReferenceIR("vertex", 1, 0),
        SketchReferenceIR("center", 1, 1),
        SketchReferenceIR("curve", 2),
    ],
)
@pytest.mark.verifies("VER-SKREF-INVALID", id="TEST-SKREF-INVALID")
def test_invalid_reference_in_owner(reference):
    """Given: A contour, circle and rectangle in one sketch.
    When: Resolve an absent, incompatible or unsupported member.
    Then: Reject the address rather than choosing an alternative.
    """
    sketch = SketchIR(
        "Profile", Plane.XY, (_path(), Circle2DIR(5), Rectangle2DIR(2, 3))
    )
    with pytest.raises(ForgeError) as caught:
        resolve_sketch_reference(sketch, reference)
    assert caught.value.code == "INVALID_SKETCH_REFERENCE"


@pytest.mark.verifies("VER-SKREF-COMPAT", id="TEST-SKREF-COMPAT")
def test_reference_does_not_change_existing_sketch_wire():
    """Given: A closed contour and circle with existing sketch serialization.
    When: Resolve semantic curve and datum addresses.
    Then: No relationship, generated identifier or coordinates are added.
    """
    path, circle = _path(), Circle2DIR(5)
    sketch = SketchIR("Profile", Plane.XY, (path, circle))
    expected = {
        "type": "sketch",
        "name": "Profile",
        "plane": "XY",
        "entities": [path.to_dict(), circle.to_dict()],
    }
    assert sketch.to_dict() == expected
    sketch_reference(sketch, path, "center", "round")
    sketch_reference(sketch, circle, "curve")
    sketch_reference(sketch, None, "axis_y")
    assert sketch.to_dict() == expected


def test_independent_sketch_entity_uses_existing_owner_and_placement_contract():
    """Given: A neutral entity subtype with no concrete SketchIR type case.
    When: Translate it by an editable dimension and register both snapshots.
    Then: Preserve the original entity, symbolic dependency and exact local slots.
    """

    @dataclass(frozen=True)
    class IndependentEntity(Entity2DIR):
        position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

        def with_position(self, position):
            return replace(self, position=position)

        def to_dict(self) -> dict[str, object]:
            return {"type": "independent_entity"}

    offset = ParameterIR("offset_mm", LiteralIR(8), "mm")
    original = IndependentEntity((2, 3))
    moved = Move2DIR(original, (offset, 4))
    sketch = SketchIR("Owner", Plane.XY, (original, moved))
    assert sketch.entity_source(0) is original
    assert sketch.entity_source(1) is moved
    assert moved.source is original
    assert moved.operations[0] is moved
    assert original.position == (2, 3)
    evaluated = sketch.entity_geometry(1)
    assert isinstance(evaluated, IndependentEntity)
    assert scalar_value(evaluated.position[0]) == 10
    assert evaluated.position[1] == 7
    assert isinstance(evaluated.position[0], ScalarIR)


@pytest.mark.parametrize(
    "profile",
    [
        Boolean2DIR("cut", Circle2DIR(8), Circle2DIR(3)),
        Move2DIR(
            PathIR(
                (
                    PathVertexIR((0, 0)),
                    PathVertexIR((2, 0)),
                ),
                (LineSegmentIR("edge"),),
                closed=False,
            ),
            (2, 3),
        ),
    ],
)
def test_independent_planar_expression_is_not_a_sketch_entity(profile):
    """Given: An independent planar Boolean or moved open path.
    When: Use it as a directly authored closed sketch entity.
    Then: Reject expressions that do not evaluate to one closed entity.
    """
    assert not isinstance(profile, Entity2DIR)
    with pytest.raises(ForgeError, match="Expected typed entities"):
        SketchIR("Owner", Plane.XY, (profile,))


def test_sketch_entity_translation_preserves_positional_constructor_and_payload():
    """Given: A rectangle created with an explicit positional XY argument.
    When: Translate its local geometry through the shared entity contract.
    Then: Preserve dimensions and serialized placement without changing the source.
    """
    original = Rectangle2DIR(10, 6, (1, 2))
    moved = original.translated(3, 4)
    assert original.position == (1, 2)
    assert moved.to_dict() == {
        "type": "rectangle2d",
        "length": 10,
        "width": 6,
        "position": [4, 6],
    }


def test_transformed_sketch_reference_uses_exact_expression():
    """Given: A contour with a retained Move operation.
    When: Bind a named curve and evaluate the owned geometry.
    Then: The current expression identifies the owner, not its calculated contour.
    """
    original = _path()
    moved = Move2DIR(original, (5, 3))
    sketch = SketchIR("Owner", Plane.XY, (moved,))
    reference = sketch_reference(sketch, moved, "curve", "round")
    assert reference.entity == 0
    assert reference.member == 1
    geometry = resolve_sketch_reference(sketch, reference)
    assert isinstance(geometry, PathIR)
    assert geometry.position == (5, 3)
    assert sketch.entity_source(0) is moved
    for other in (original, geometry, Move2DIR(original, (5, 3))):
        with pytest.raises(ForgeError, match="exactly one owned"):
            sketch_reference(sketch, other, "curve", "round")

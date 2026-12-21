"""Explicit instances share definitions without inheriting placement."""

import pytest

from cbpf import (
    Anchor,
    Box,
    Component,
    ForgeError,
    Material,
    Parameter,
    assembly,
    component,
)
from cbpf.frontend.authoring import collect_roots
from cbpf.frontend.components.component import ordered_occurrence_roots
from cbpf.ir.component import ComponentIR, OccurrenceIR
from cbpf.ir.pose import OwnerPoses


@pytest.mark.verifies(
    "VER-OCCURRENCE-INSTANCE-REUSE", id="TEST-OCCURRENCE-INSTANCE-REUSE"
)
def test_instances_share_canonical_arguments_but_not_placement():
    """Given: A placed first instance and equivalent or distinct arguments.
    When: Instantiate and copy the definition.
    Then: Share only compatible definitions with independent pose intent.
    """

    @component
    class Part:
        width_mm = 10

        def build(self):
            return Box(self.width_mm, 6, 4)

    with collect_roots() as roots:
        first = Part.instance(name="First").at(x=20, rotation=(0, 0, 90))
        second = Part.instance(width_mm=10, name="Second").move(y=5)
        third = Part.instance(12)
        copied = first.copy()
        ordinary = Part()
        assert len(roots) == 7
    first_ir = first.to_ir()
    second_ir = second.to_ir()
    assert isinstance(first_ir, ComponentIR)
    assert isinstance(second_ir, OccurrenceIR)
    assert second_ir.source is first_ir and not second_ir.inherit_pose
    assert copied.to_ir().source is first_ir and copied.to_ir().inherit_pose
    assert isinstance(third.to_ir(), ComponentIR)
    assert ordinary.to_ir() is not first_ir


@pytest.mark.verifies("VER-PRES-IMMUTABLE-FACTORY", id="TEST-PRES-IMMUTABLE-FACTORY")
def test_variants_are_immutable_and_normalized():
    """Given: Independent material and color variants.
    When: Instantiate equivalent Red variants, Blue and the original.
    Then: Only equivalent presentation shares one definition.
    """

    @component
    class Part:
        def build(self):
            return Box(10, 6, 4)

    petg = Material("PETG", density_g_cm3=1.27)
    red = Part.with_material(petg).with_appearance("Red")
    same = Part.with_appearance("#ff0000").with_material(petg)
    blue = red.with_appearance("Blue")
    with collect_roots() as roots:
        assert not roots
        first = red.instance().to_ir()
        second = same.instance().to_ir()
        third = blue.instance().to_ir()
        original = Part.instance().to_ir()
    assert isinstance(first, ComponentIR)
    assert isinstance(second, OccurrenceIR) and second.source is first
    assert first.material is petg and first.appearance == "#FF0000"
    assert third.appearance == "#0000FF"
    assert original.material is None and original.appearance is None


def test_registry_is_owner_local_and_preserves_symbolic_identity():
    """Given: Two distinct symbolic bindings and independent owners.
    When: Instantiate the same factory.
    Then: Never alias across owners or distinct symbolic declarations.
    """

    @component
    class Part:
        def __init__(self, width_mm=10):
            self.width_mm = width_mm

        def build(self):
            return Box(self.width_mm, 6, 4)

    width = Parameter("width_mm", 10)
    other = Parameter("other_mm", 10)
    with collect_roots():
        with Component("A") as a:
            first = Part.instance(width)
            second = Part.instance(width_mm=width)
            distinct = Part.instance(other)
        with Component("B") as b:
            Part.instance(width)
    assert second.to_ir().source is first.to_ir()
    assert isinstance(distinct.to_ir(), ComponentIR)
    assert a.to_ir().objects[0] is not b.to_ir().objects[0]
    with collect_roots():
        assert isinstance(Part.instance(width).to_ir(), ComponentIR)


def test_failed_instance_does_not_cache_or_register():
    """Given: A failing build.
    When: Retry after correcting its build condition.
    Then: No failed root or cached definition remains.
    """
    fail = True

    @component
    class Part:
        def build(self):
            Box(10, 6, 4)
            if fail:
                raise ValueError("failed")

    with collect_roots() as roots:
        with pytest.raises(ValueError, match="failed"):
            Part.instance()
        assert not roots
        fail = False
        first = Part.instance()
        second = Part.instance()
        assert second.to_ir().source is first.to_ir()


def test_mutable_instance_parameters_rejected_without_changing_normal_call():
    """Given: A constructor that accepts a mutable argument.
    When: Request reusable instantiation and then an ordinary call.
    Then: Reject unsafe cache identity while retaining the ordinary call.
    """

    @component
    class Part:
        def __init__(self, values):
            self.values = values

        def build(self):
            return Box(self.values[0], 6, 4)

    with collect_roots() as roots:
        with pytest.raises(ForgeError, match="immutable scalar"):
            Part.instance([10])
        assert not roots
        Part([10])
        assert len(roots) == 1


def test_fresh_instance_datum_alignment_ignores_first_rotation():
    """Given: A support and a first instance moved and rotated away.
    When: Align a second fresh instance by its local cardinal datum.
    Then: Its datum pose starts at identity rather than the earlier placement.
    """

    @component
    class Part:
        def build(self):
            return Box(10, 6, 4)

    with collect_roots() as roots:
        with Component("Support") as support:
            Box(20, 20, 10)
        first = Part.instance().at(x=50, rotation=(0, 0, 90))
        second = Part.instance()
        second.align(support.datum(Anchor.RIGHT), second.datum(Anchor.LEFT))
        action = tuple(roots.values())[-1]
        poses = OwnerPoses.from_objects(ordered_occurrence_roots(roots.values()))
    assert action.target is second.to_ir()
    assert action.xyz is None
    assert poses.pose_of(second.to_ir()).position == (15, 0, 0)
    assert first.to_ir() is second.to_ir().source


def test_reusable_named_assembly_instances_share_child_definitions():
    """Given: A named reusable assembly containing two linked part instances.
    When: Instantiate the complete assembly twice with independent placements.
    Then: Share the assembly definition and retain its local child identities.
    """

    @component
    class Part:
        def build(self):
            return Box(10, 6, 4)

    @assembly
    class Pair:
        def build(self):
            first = Part.instance()
            second = Part.instance().at(x=20)
            return first + second

    with collect_roots():
        left = Pair.instance(name="Left").at(x=-40)
        right = Pair.instance(name="Right").at(x=40)
    definition = left.to_ir()
    link = right.to_ir()
    assert isinstance(definition, ComponentIR) and definition.assembly
    assert isinstance(link, OccurrenceIR)
    assert link.source is definition and not link.inherit_pose
    child, child_link, _ = definition.objects
    assert isinstance(child, ComponentIR)
    assert isinstance(child_link, OccurrenceIR)
    assert child_link.source is child and not child_link.inherit_pose

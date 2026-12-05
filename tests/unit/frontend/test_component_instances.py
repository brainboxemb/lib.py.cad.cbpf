"""Explicit instances share definitions without inheriting placement."""

import pytest

from forge import Box, Component, ForgeError, Material, Parameter, component
from forge.frontend.authoring import collect_roots
from forge.ir.component import ComponentIR, OccurrenceIR
from forge.model_compiler import compile_model_source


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


@pytest.mark.parametrize(
    "root",
    [
        "model = Part.instance(width_mm=12)",
        'Red = Part.with_appearance("Red")\nmodel = Red.instance(width_mm=12)',
        'model = Part.with_appearance("Red").instance(width_mm=12)',
    ],
)
def test_explicit_instance_root_binds_parameters(root):
    """Given: A local reusable factory or immutable variant.
    When: Select an explicit standalone instance root.
    Then: Bind the same editable constructor fields as the ordinary root.
    """
    source = """
from forge import Box, component

@component
class Part:
    width_mm = 10

    def build(self):
        return Box(self.width_mm, 6, 4)

"""
    model = compile_model_source(source + root, "instance_root.py")
    assert [item.name for item in model.parameters] == ["width_mm"]
    assert len(model.objects) == 1
    assert isinstance(model.objects[0], ComponentIR)


def test_mutable_instance_parameters_rejected_without_changing_normal_call():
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

"""Radius and diameter are alternative authoring conventions, not new geometry."""

import pytest

from cbpf import Circle2D, Cone, Cylinder, ForgeError, Parameter, Sphere, Torus
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value


@pytest.mark.verifies("VER-ROUND-SPHERE-ALIAS", id="TEST-ROUND-SPHERE-ALIAS")
def test_sphere_retains_legacy_positional_radius():
    """Preserve equivalent legacy sphere authoring.

    Given: A sphere with radius 10.
    When: Author the same sphere with radius aliases and diameter 20.
    Then: All produce the same IR with radius 10.
    """
    expected = Sphere(10).to_ir().to_dict()
    assert expected["geometry"]["radius"] == 10
    assert Sphere(radius=10).to_ir().to_dict() == expected
    assert Sphere(r=10).to_ir().to_dict() == expected
    assert Sphere(d=20).to_ir().to_dict() == expected


@pytest.mark.verifies("VER-ROUND-EQUIVALENT", id="TEST-ROUND-EQUIVALENT")
def test_radius_diameter_equivalent_intent():
    """Normalize round primitive dimensions.

    Given: Equivalent radii and diameters for circles, cylinders and cones.
    When: Author them using both public sizing conventions.
    Then: IR is equal, including the zero-radius cone tip.
    """
    assert Circle2D(r=5).to_ir() == Circle2D(d=10).to_ir()
    assert Cylinder(r=5, h=20).to_ir() == Cylinder(d=10, h=20).to_ir()
    expected = Cone(d=40, top_d=20, h=30).to_ir()
    assert Cone(r=20, top_r=10, h=30).to_ir() == expected
    assert Cone(d=40, top_r=10, h=30).to_ir() == expected
    assert Cone(r=20, top_d=20, h=30).to_ir() == expected
    assert Cone(r=20, h=30).to_ir() == Cone(d=40, top_d=0, h=30).to_ir()
    assert Cone(r=20, top_r=0, h=30).to_ir() == Cone(d=40, h=30).to_ir()


@pytest.mark.parametrize(
    "constructor,kwargs",
    [
        (Sphere, {}),
        (Sphere, {"r": 5, "d": 10}),
        (Sphere, {"radius": 5, "r": 5}),
        (Sphere, {"radius": 5, "d": 10}),
        (Sphere, {"d": True}),
        (Sphere, {"r": 0}),
        (Circle2D, {}),
        (Circle2D, {"r": 5, "d": 10}),
        (Circle2D, {"r": True}),
        (Circle2D, {"r": -1}),
        (Cylinder, {"h": 20}),
        (Cylinder, {"d": 10, "r": 5, "h": 20}),
        (Cylinder, {"r": True, "h": 20}),
        (Cone, {"h": 20}),
        (Cone, {"d": 10, "r": 5, "h": 20}),
        (Cone, {"d": 10, "top_d": 0, "top_r": 0, "h": 20}),
        (Cone, {"r": 5, "top_r": True, "h": 20}),
        (Cone, {"r": 5, "top_r": -1, "h": 20}),
    ],
)
@pytest.mark.verifies("VER-ROUND-INVALID", id="TEST-ROUND-INVALID")
def test_invalid_round_size_selection(constructor, kwargs):
    """Reject missing, conflicting or invalid round dimensions.

    Given: A round primitive and invalid constructor arguments.
    When: Invoke its public constructor.
    Then: The model-definition diagnostic reports INVALID_DIMENSION.
    """
    with pytest.raises(ForgeError) as caught:
        constructor(**kwargs)
    assert caught.value.code == "INVALID_DIMENSION"
    assert caught.value.phase == "model_definition"


@pytest.mark.verifies("VER-ROUND-SYMBOLIC", id="TEST-ROUND-SYMBOLIC")
def test_symbolic_size_conversion_retains_parameter_identity():
    """Retain symbolic size conversions.

    Given: One named size shared across four primitive families.
    When: Build a neutral model using radius and diameter inputs.
    Then: One parameter survives and converted dimensions retain expression IR.
    """
    size = Parameter("size_mm", 10)
    sphere = Sphere(d=size).to_ir()
    cylinder = Cylinder(r=size, h=20).to_ir()
    cone = Cone(r=size, h=20, top_r=size / 2).to_ir()
    circle = Circle2D(r=size).extrude(10).to_ir()
    model = ModelIR((sphere, cylinder, cone, circle))
    assert [parameter.name for parameter in model.parameters] == ["size_mm"]
    assert scalar_value(sphere.geometry.radius) == 5
    assert scalar_value(cylinder.geometry.diameter) == 20
    assert scalar_value(cone.geometry.diameter) == 20
    assert scalar_value(cone.geometry.top_diameter) == 10
    assert sphere.geometry.radius.to_dict()["type"] == "binary"
    assert cylinder.geometry.diameter.to_dict()["type"] == "binary"


@pytest.mark.parametrize(
    "kwargs",
    [{"d": 0, "h": 30}, {"d": 40, "h": -1}, {"d": 40, "h": 30, "top_d": -1}],
)
def test_invalid_cone(kwargs):
    """Reject invalid cone dimensions.

    Given: Zero base diameter, negative height or negative top diameter.
    When: Construct a cone.
    Then: ForgeError rejects each invalid dimension.
    """
    with pytest.raises(ForgeError):
        Cone(**kwargs)


@pytest.mark.parametrize("major,minor", [(0, 5), (30, 0), (5, 5), (5, 6)])
def test_invalid_torus(major, minor):
    """Reject invalid torus radii.

    Given: Zero major or minor radius, or a minor radius at least as large as the major.
    When: Construct a torus.
    Then: ForgeError rejects each invalid radius combination.
    """
    with pytest.raises(ForgeError):
        Torus(major=major, minor=minor)

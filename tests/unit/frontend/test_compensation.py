"""Independent scalar compensation expectations."""

from dataclasses import FrozenInstanceError

import pytest

from cbpf import Box, Compensation, ForgeError, Parameter, c_grow, c_shrink, num
from cbpf.frontend.parameters import Expression
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-COMPENSATION-ARITHMETIC", id="TEST-COMPENSATION-ARITHMETIC")
@pytest.mark.parametrize(
    ("nominal", "policy", "faces", "grown", "shrunk"),
    [
        (10, Compensation(), 2, 10, 10),
        (10, Compensation(fixed=0.1), 2, 10.2, 9.8),
        (100, Compensation(relative=0.005), 2, 101, 99),
        (20, Compensation(fixed=0.1, relative=0.005), 1, 20.2, 19.8),
        (10, Compensation(relative=0.005, minimum=0.15), 2, 10.3, 9.7),
        (30, Compensation(relative=0.005, minimum=0.15), 2, 30.3, 29.7),
        (40, Compensation(relative=0.005, minimum=0.15), 2, 40.4, 39.6),
        (100, Compensation(relative=0.005, maximum=0.2), 2, 100.4, 99.6),
        (40, Compensation(relative=0.005, maximum=0.2), 2, 40.4, 39.6),
        (10, Compensation(relative=0.005, maximum=0.2), 2, 10.1, 9.9),
        (10, Compensation(0.1, 0.005, 0.2, 0.3), 2, 10.4, 9.6),
        (100, Compensation(0.1, 0.005, 0.2, 0.3), 2, 100.6, 99.4),
        (10, -0.1, 1, 9.9, 10.1),
        (0, 0.1, 2, 0.2, -0.2),
    ],
)
def test_compensation_arithmetic(nominal, policy, faces, grown, shrunk):
    """Given: Explicit per-side corrections and independently specified values.
    When: Grow and shrink the nominal with one or two affected sides.
    Then: Clamp before multiplication and preserve signed scalar arithmetic.
    """
    assert c_grow(nominal, policy, faces=faces) == pytest.approx(grown)
    assert c_shrink(nominal, policy, faces=faces) == pytest.approx(shrunk)


@pytest.mark.verifies("VER-COMPENSATION-INVALID", id="TEST-COMPENSATION-POLICY")
@pytest.mark.parametrize(
    "kwargs",
    [
        {"fixed": True},
        {"relative": float("inf")},
        {"minimum": float("nan")},
        {"maximum": float("-inf")},
        {"minimum": 0.2, "maximum": 0.1},
        {"fixed": "0.1"},
        {"minimum": Parameter("limit_mm", 1)},
    ],
)
def test_invalid_policy(kwargs):
    """Given: A policy with an invalid field or inverted bounds.
    When: Construct the immutable policy.
    Then: Reject it before any geometry is authored.
    """
    with pytest.raises(ForgeError):
        Compensation(**kwargs)


@pytest.mark.verifies("VER-COMPENSATION-INVALID", id="TEST-COMPENSATION-FACES")
@pytest.mark.parametrize("faces", [True, 0, -1, 3, 1.0, "2"])
def test_invalid_faces(faces):
    """Given: A side count outside the supported integer domain.
    When: Grow or shrink a dimension.
    Then: Reject the side count with a structured diagnostic.
    """
    with pytest.raises(ForgeError, match="faces must be"):
        c_grow(10, 0.1, faces=faces)
    with pytest.raises(ForgeError, match="faces must be"):
        c_shrink(10, 0.1, faces=faces)


@pytest.mark.verifies("VER-COMPENSATION-INVALID", id="TEST-COMPENSATION-SCALAR")
@pytest.mark.parametrize("value", [True, float("inf"), float("nan"), "10", object()])
def test_invalid_scalar(value):
    """Given: A nonfinite or nonnumeric scalar.
    When: Use it as a nominal or an explicit correction.
    Then: Reject it rather than silently computing a dimension.
    """
    with pytest.raises(ForgeError):
        c_grow(value, 0.1)
    with pytest.raises(ForgeError):
        c_shrink(10, value)


def test_policy_is_immutable_and_zero_is_identity():
    """Given: A zero policy and an editable dimension.
    When: Attempt mutation and apply zero correction.
    Then: The policy is frozen and the original parameter identity survives.
    """
    policy = Compensation()
    with pytest.raises(FrozenInstanceError):
        policy.fixed = 1
    nominal = Parameter("nominal_mm", 10)
    assert c_grow(nominal, policy) is nominal
    assert c_shrink(nominal, 0) is nominal


@pytest.mark.verifies(
    "VER-COMPENSATION-DEPENDENCIES", id="TEST-COMPENSATION-DEPENDENCIES"
)
def test_symbolic_policy_and_explicit_scalar_keep_dependencies():
    """Given: One editable nominal and one explicit editable correction.
    When: Use a bounded policy and direct scalar correction in a Box.
    Then: Keep exactly two original parameters and explicit dimensional roles.
    """
    nominal = Parameter("nominal_mm", 10)
    clearance = Parameter("clearance_mm", 0.1)
    grown = c_grow(nominal, Compensation(relative=0.005, minimum=0.15, maximum=0.2))
    shrunk = c_shrink(nominal, clearance, faces=1)
    assert isinstance(grown, Expression)
    assert isinstance(shrunk, Expression)
    assert num(grown) == pytest.approx(10.3)
    assert num(shrunk) == pytest.approx(9.9)
    model = ModelIR((Box(grown, shrunk, 4).to_ir(),))
    assert [(p.name, p.unit) for p in model.parameters] == [
        ("nominal_mm", "mm"),
        ("clearance_mm", "mm"),
    ]
    assert grown.ir.to_dict()["operator"] == "+"
    assert shrunk.ir.to_dict()["operator"] == "-"


def test_compensation_uses_canonical_length():
    """Given: A nominal dimension declared in centimeters.
    When: Apply mm-based fixed and proportional correction.
    Then: Preserve the display unit and return the canonical length.
    """
    nominal = Parameter("nominal_cm", 1)
    result = c_grow(nominal, Compensation(fixed=0.1, relative=0.005))
    assert num(result) == pytest.approx(10.3)
    model = ModelIR((Box(result, 10, 4).to_ir(),))
    assert model.parameters[0].unit == "cm"

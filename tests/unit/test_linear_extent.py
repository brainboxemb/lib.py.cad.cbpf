"""Shared count/extent authoring and exact distance lowering."""

import pytest

from cbpf import Box, Circle2D, Cylinder, ForgeError, Parameter, Sketch
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("count", [1, 4])
@pytest.mark.parametrize("symbolic", [False, True])
@pytest.mark.verifies("VER-PAT-LINEAR-EXTENT-IR", id="TEST-PAT-LINEAR-EXTENT-IR")
def test_shared_linear_extent_contract(count, symbolic):
    """Given: A body, an applied cut and a sketch row.
    When: Author the same count and extent on each source.
    Then: Preserve the expressions, original-inclusive count and source binding.
    """
    n = Parameter("copies_count", count) if symbolic else count
    length = Parameter("extent_mm", 90) if symbolic else 90
    stock = Box(240, 40, 8)
    tool = Cylinder(d=4, h=20)
    plate = stock - tool
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.linear_pattern(seed, count=n, extent=length)
    for result in (
        Box(4, 3, 2).linear_pattern(count=n, extent=length),
        plate.linear_pattern(tool, count=n, extent=length),
    ):
        ir = result.to_ir()
        payload = ir.geometry.to_dict()
        assert payload["spacing"] == []
        assert payload["extent"] == (length.ir.to_dict() if symbolic else 90)
        command = ShapeTranslator().translate_shape(ir)[-1].command
        assert command.count == count
        assert command.params["count1"] == ("copies_count" if symbolic else count)
        assert command.params["extent1"] == ("extent_mm" if symbolic else 90)
        assert command.params["distance1"] == "count_extent"
        assert "spacing1" not in command.params
        assert bool(command.feature_sources) is ir.geometry.has_feature_source
        model = ModelIR((ir,))
        assert {p.name: p.unit for p in model.parameters} == (
            {"copies_count": "", "extent_mm": "mm"} if symbolic else {}
        )
    ir = sketch.to_ir()
    pattern = ir.patterns[0]
    assert pattern.to_dict()["spacing"] is None
    assert pattern.to_dict()["extent"] == (length.ir.to_dict() if symbolic else 90)
    command = translate_pattern(pattern)
    assert command.copies == count - 1
    assert command.params["count"] == ("copies_count" if symbolic else count)
    assert command.params["extent1"] == ("extent_mm" if symbolic else 90)
    assert command.params["distance1"] == "count_extent"
    assert "spacing" not in command.params
    assert command.grid is not None
    assert command.grid.pitch[0] == (0 if count == 1 else 30)
    assert {p.name: p.unit for p in ModelIR((ir,)).parameters} == (
        {"copies_count": "", "extent_mm": "mm"} if symbolic else {}
    )


@pytest.mark.parametrize(
    "arguments",
    [
        {},
        {"extent": 0},
        {"extent": -90},
        {"extent": True},
        {"spacing": 30, "extent": 90},
    ],
)
@pytest.mark.verifies("VER-PAT-LINEAR-EXTENT-IR", id="TEST-PAT-LINEAR-EXTENT-INVALID")
def test_distance_exclusivity_and_validation(arguments):
    """Given: Missing, conflicting or invalid distance input.
    When: Author a body or sketch row.
    Then: Reject the invalid definition at its neutral boundary.
    """
    with pytest.raises(ForgeError):
        Box(4, 3, 2).linear_pattern(count=4, **arguments)
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        with pytest.raises(ForgeError):
            sketch.linear_pattern(seed, count=4, **arguments)


@pytest.mark.parametrize("count", [0, -1, 1.5, 501, True])
def test_extent_does_not_change_count_validation(count):
    """Given: An invalid count with a positive extent.
    When: Author an extent row in either domain.
    Then: Reject the invalid count without computing a pitch.
    """
    with pytest.raises(ForgeError):
        Box(4, 3, 2).linear_pattern(count=count, extent=90)
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        with pytest.raises(ForgeError):
            sketch.linear_pattern(seed, count=count, extent=90)


@pytest.mark.verifies("VER-PAT-LINEAR-EXTENT-IR", id="TEST-PAT-LINEAR-EXTENT-GRID")
def test_extent_grid_collapsed_axes():
    """Given: A count-one row and a four-instance row.
    When: Resolve actual circle positions into initial indices.
    Then: Resolve the seed without division and reject off-axis copies.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.linear_pattern(seed, count=1, extent=90)
        sketch.linear_pattern(seed, count=4, extent=90)
    single, row = [
        translate_pattern(pattern).grid for pattern in sketch.to_ir().patterns
    ]
    assert single is not None and row is not None
    curves = [
        {"id": str(i), "type": "circle", "center_at": [i * 30, 0]} for i in range(4)
    ]
    assert single.resolve("0", ("0",), {"curves": curves[:1]}) == {(0, 0): "0"}
    assert row.resolve("0", ("0", "1", "2", "3"), {"curves": curves}) == {
        (i, 0): str(i) for i in range(4)
    }
    curves[-1]["center_at"] = [90, 1]
    with pytest.raises(ForgeError, match="authored grid"):
        row.resolve("0", ("0", "1", "2", "3"), {"curves": curves})


def test_extent_suppression_boundary():
    """Given: A distance-defined row and a request for omission or zero count.
    When: Author a currently unqualified suppression combination.
    Then: Reject it explicitly; ordinary spacing remains available.
    """
    stock = Box(240, 40, 8)
    tool = Cylinder(d=4, h=20)
    plate = stock - tool
    with pytest.raises(ForgeError):
        plate.linear_pattern(tool, count=4, extent=90, suppress=[1])
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        with pytest.raises(ForgeError):
            sketch.linear_pattern(seed, count=4, extent=90, auto_suppress=True)

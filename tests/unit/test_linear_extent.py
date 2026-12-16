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
    When: Author a feature omission or sketch automatic suppression.
    Then: Map the qualified omission and preserve the automatic suppression limit.
    """
    stock = Box(240, 40, 8)
    tool = Cylinder(d=4, h=20)
    plate = stock - tool
    pattern = plate.linear_pattern(tool, count=4, extent=90, suppress=[1])
    command = ShapeTranslator().translate_shape(pattern.to_ir())[-1].command
    assert command.params["skip"] == [2]
    with pytest.raises(ForgeError):
        Box(4, 3, 2).linear_pattern(count=4, extent=90, suppress=[1])
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        with pytest.raises(ForgeError):
            sketch.linear_pattern(seed, count=4, extent=90, auto_suppress=True)


@pytest.mark.parametrize(
    "arguments, alignment, reversed, stations",
    [
        (
            {"count": 5, "spacing_list": [10, 20, 30]},
            "start",
            False,
            (0, 10, 30, 60, 70),
        ),
        (
            {"count": 5, "spacing_list": [10, 20, 30]},
            "center",
            True,
            (0, -10, 10, -30, 30),
        ),
        ({"spacing": 30, "extent": 80}, "start", False, (0, 30, 60)),
        (
            {"spacing": 30, "extent": 80, "copy_at_end": True},
            "end",
            False,
            (0, -30, -60, -80),
        ),
        (
            {"spacing": 30, "extent": 80, "copy_at_end": True},
            "center",
            True,
            (0, -30, 30, -40, 40),
        ),
        (
            {"spacing": 10.1, "extent": 30.3 - 1e-10, "copy_at_end": True},
            "start",
            False,
            (0, 10.1, 20.2, 30.3),
        ),
    ],
)
@pytest.mark.verifies("VER-PAT-LINEAR-DISTANCES-IR", id="TEST-PAT-LINEAR-DISTANCES-IR")
def test_linear_distance_modes(arguments, alignment, reversed, stations):
    """Given: A cyclic list or derived-count row in both domains.
    When: Author it and translate the same distance choice.
    Then: Preserve the authored inputs and exact initial observed positions.
    """
    kwargs = {**arguments, "alignment": alignment, "reversed": reversed}
    body = Box(4, 3, 2).linear_pattern(**kwargs).to_ir()
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.linear_pattern(seed, **kwargs)
    row = sketch.to_ir().patterns[0]
    body_command = ShapeTranslator().translate_shape(body)[-1].command
    sketch_command = translate_pattern(row)
    assert body.geometry.initial_counts == (len(stations),)
    assert row.initial_shape == (len(stations), 1)
    assert row.initial_row[0] == pytest.approx(stations)
    assert body_command.count == len(stations)
    assert sketch_command.copies == len(stations) - 1
    has_list = "spacing_list" in arguments
    mode = "count_list" if has_list else "spacing_extent"
    assert (
        body_command.params["distance1"] == sketch_command.params["distance1"] == mode
    )
    for params, count_key, spacing_key in (
        (body_command.params, "count1", "spacing1"),
        (sketch_command.params, "count", "spacing"),
    ):
        if has_list:
            assert params[count_key] == arguments["count"]
            assert params["spacing_list1"] == arguments["spacing_list"]
            assert spacing_key not in params
        else:
            assert count_key not in params
            assert params[spacing_key] == arguments["spacing"]
            assert params["extent1"] == arguments["extent"]
            assert params.get("copy_at_end1", False) == arguments.get(
                "copy_at_end", False
            )
    assert ("count" in row.to_dict()) == has_list
    assert bool(body.geometry.to_dict()["counts"]) == has_list
    grid = sketch_command.grid
    assert grid is not None
    curves = [
        {"id": str(i), "type": "circle", "center_at": [offset, 0]}
        for i, offset in enumerate(stations)
    ]
    identities = tuple(str(i) for i in range(len(stations)))
    expected = {
        (i, 0): str(slot)
        for i, slot in enumerate(sorted(range(len(stations)), key=stations.__getitem__))
    }
    assert grid.resolve("0", identities, {"curves": curves[::-1]}) == expected
    curves[-1]["center_at"][0] += 1
    with pytest.raises(ForgeError):
        grid.resolve("0", identities, {"curves": curves})


@pytest.mark.parametrize(
    "arguments",
    [
        {"spacing": 30},
        {"extent": 90},
        {"count": 4, "spacing": 30, "extent": 90},
        {"count": 4, "spacing_list": []},
        {"count": 1, "spacing_list": [10, 0]},
        {"count": 4, "spacing": 10, "spacing_list": [10]},
        {"count": 4, "spacing_list": [10], "copy_at_end": True},
        {"spacing": -10, "extent": 80},
        {"spacing": 30, "extent": 20},
        {"spacing": 30, "extent": 40, "alignment": "center"},
        {"spacing": 1, "extent": 500},
        {"spacing": 1, "extent": 499.5, "copy_at_end": True},
        {"spacing": 10, "extent": 80, "copy_at_end": 1},
    ],
)
@pytest.mark.verifies(
    "VER-PAT-LINEAR-DISTANCES-IR", id="TEST-PAT-LINEAR-DISTANCES-INVALID"
)
def test_invalid_linear_distance_modes(arguments):
    """Given: Ambiguous distances, invalid gaps or excessive derived quantity.
    When: Author the row in either domain.
    Then: Reject before creating a pattern.
    """
    with pytest.raises(ForgeError):
        Box(4, 3, 2).linear_pattern(**arguments)
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        with pytest.raises(ForgeError):
            sketch.linear_pattern(seed, **arguments)
    assert not sketch.to_ir().patterns


@pytest.mark.verifies(
    "VER-PAT-LINEAR-DISTANCES-IR", id="TEST-PAT-LINEAR-DISTANCES-SYMBOLIC"
)
def test_linear_distance_parameters():
    """Given: Authored length parameters in both new distance choices.
    When: Serialize and lower.
    Then: Retain the length roles and expressions without a synthetic count.
    """
    count = Parameter("copies_count", 5)
    gap = Parameter("gap_mm", 10)
    extent = Parameter("extent_mm", 80)
    for kwargs, expected_units in (
        (
            {"count": count, "spacing_list": [gap, 20, 30]},
            {"copies_count": "", "gap_mm": "mm"},
        ),
        (
            {"spacing": gap, "extent": extent, "copy_at_end": True},
            {"gap_mm": "mm", "extent_mm": "mm"},
        ),
    ):
        body = Box(4, 3, 2).linear_pattern(**kwargs).to_ir()
        with Sketch() as sketch:
            seed = Circle2D(d=4)
            sketch.linear_pattern(seed, **kwargs)
        ir = sketch.to_ir()
        for model in (ModelIR((body,)), ModelIR((ir,))):
            assert {p.name: p.unit for p in model.parameters} == expected_units
        commands = (
            ShapeTranslator().translate_shape(body)[-1].command,
            translate_pattern(ir.patterns[0]),
        )
        for command in commands:
            if "count" in kwargs:
                assert command.params["spacing_list1"] == ["gap_mm", 20, 30]
            else:
                assert command.params["extent1"] == "extent_mm"
                assert "count" not in command.params and "count1" not in command.params


def test_nonuniform_grid_refuses_ambiguous_station_binding():
    """Given: Two initial station positions inside the observation tolerance.
    When: Bind measured circle identities to a nonuniform row.
    Then: Refuse ambiguity instead of selecting the first matching curve.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.linear_pattern(seed, count=2, spacing_list=[0.0000005])
    grid = translate_pattern(sketch.to_ir().patterns[0]).grid
    assert grid is not None
    curves = [
        {"id": "seed", "type": "circle", "center_at": [0, 0]},
        {"id": "copy", "type": "circle", "center_at": [0.0000005, 0]},
    ]
    with pytest.raises(ForgeError, match="one authored station"):
        grid.resolve("seed", ("seed", "copy"), {"curves": curves})

"""Independent rectangular direction distance contracts."""

import pytest

from cbpf import Box, Circle2D, Cylinder, ForgeError, Parameter, Sketch
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir.model import ModelIR

# Literal, independent station and command oracles; never call the production
# station evaluator to construct expected geometry.
X = (
    (3, -10, None, None, False, (0, -10, -20), None),
    (4, None, 30, None, False, (0, 10, 20, 30), "count_extent"),
    (5, None, None, [10, 20, 30], False, (0, 10, 30, 60, 70), "count_list"),
    (None, 30, 80, None, True, (0, 30, 60, 80), "spacing_extent"),
)
Y = (
    (2, 15, None, None, False, (0, -15), None),
    (3, None, 40, None, False, (0, -20, -40), "count_extent"),
    (4, None, None, [12, 8], False, (0, -12, -20, -32), "count_list"),
    (None, 20, 55, None, False, (0, -20, -40), "spacing_extent"),
)


@pytest.mark.parametrize("x", X)
@pytest.mark.parametrize("y", Y)
@pytest.mark.verifies(
    "VER-PAT-RECTANGULAR-DISTANCES-IR", id="TEST-PAT-RECTANGULAR-DISTANCES-IR"
)
def test_independent_rectangular_modes(x, y):
    """Given: Each independent X/Y distance choice.
    When: Author both public grid methods and lower the same intent.
    Then: Preserve the literal stations, exact fields and observed identities.
    """
    kwargs = {
        "count": (x[0], y[0]),
        "spacing": (x[1], y[1]),
        "extent": (x[2], y[2]),
        "spacing_list": (x[3], y[3]),
        "copy_at_end": (x[4], y[4]),
        "alignment": ("start", "end"),
    }
    body = Box(4, 3, 2).rectangular_pattern(**kwargs).to_ir()
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.rectangular_pattern(seed, **kwargs)
    row = sketch.to_ir().patterns[0]
    shape_command = ShapeTranslator().translate_shape(body)[-1].command
    sketch_command = translate_pattern(row)
    expected_shape = (len(x[5]), len(y[5]))
    assert body.geometry.initial_counts == row.initial_shape == expected_shape
    assert shape_command.count == expected_shape[0] * expected_shape[1]
    assert sketch_command.copies == shape_command.count - 1
    assert body.geometry.initial_row(0)[0] == pytest.approx(x[5])
    assert body.geometry.initial_row(1)[0] == pytest.approx(y[5])
    assert row.initial_row[0] == pytest.approx(x[5])
    assert row.initial_row2[0] == pytest.approx(y[5])
    for command, sketch_fields in ((shape_command, False), (sketch_command, True)):
        for axis, fixture in enumerate((x, y), 1):
            count_key = "count" if sketch_fields and axis == 1 else f"count{axis}"
            pitch_key = "spacing" if sketch_fields and axis == 1 else f"spacing{axis}"
            for key, value in (
                (count_key, fixture[0]),
                (pitch_key, fixture[1]),
                (f"extent{axis}", fixture[2]),
                (f"spacing_list{axis}", fixture[3]),
                (f"distance{axis}", fixture[6]),
            ):
                if value is None:
                    assert key not in command.params
                else:
                    assert command.params[key] == value
            assert command.params.get(f"copy_at_end{axis}", False) == fixture[4]
    grid = sketch_command.grid
    assert grid is not None
    curves = [
        {"id": f"{i}:{j}", "type": "circle", "center_at": [a, b]}
        for i, a in enumerate(x[5])
        for j, b in enumerate(y[5])
    ]
    identities = tuple(curve["id"] for curve in curves)
    expected = {
        (i, j): f"{a}:{b}"
        for i, a in enumerate(sorted(range(len(x[5])), key=x[5].__getitem__))
        for j, b in enumerate(sorted(range(len(y[5])), key=y[5].__getitem__))
    }
    assert grid.resolve("0:0", identities, {"curves": curves[::-1]}) == expected
    curves[-1]["center_at"][1] += 1
    with pytest.raises(ForgeError):
        grid.resolve("0:0", identities, {"curves": curves})


@pytest.mark.parametrize(
    "kwargs",
    [
        {"count": (2, 3), "spacing": (10, None)},
        {"count": (2, 3), "spacing": 10, "extent": (20, 30)},
        {"count": (2, 3), "spacing_list": ([10], [0])},
        {"count": (2, 3), "spacing_list": ([10], [])},
        {"count": (2, 3), "spacing_list": ([10], (20,))},
        {"count": (2, 3), "spacing": (10, 20), "copy_at_end": (False, True)},
        {"count": (2, None), "spacing": (10, -20), "extent": (None, 80)},
        {
            "count": (25, None),
            "spacing": (2, 10),
            "extent": (None, 195),
            "copy_at_end": (False, True),
        },
        {"count": (2, 3, 4), "spacing": 10},
        {"count": (2, 3), "spacing": (10, 20), "copy_at_end": (False, 1)},
    ],
)
@pytest.mark.verifies(
    "VER-PAT-RECTANGULAR-DISTANCES-IR", id="TEST-PAT-RECTANGULAR-DISTANCES-INVALID"
)
def test_invalid_rectangular_distances(kwargs):
    """Given: A malformed or excessive rectangular definition.
    When: Author it in both domains.
    Then: Refuse before creating a pattern.
    """
    with pytest.raises(ForgeError):
        Box(4, 3, 2).rectangular_pattern(**kwargs)
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        with pytest.raises(ForgeError):
            sketch.rectangular_pattern(seed, **kwargs)
    assert not sketch.to_ir().patterns


@pytest.mark.verifies(
    "VER-PAT-RECTANGULAR-DISTANCES-IR", id="TEST-PAT-RECTANGULAR-DISTANCES-SYMBOLIC"
)
def test_rectangular_symbolic_and_shared_pitch():
    """Given: A shared pitch and an independently derived first direction.
    When: Author both domains.
    Then: Retain the length and count roles and explicit second pitch.
    """
    gap = Parameter("gap_mm", 10)
    reach = Parameter("reach_mm", 35)
    ny = Parameter("ny_count", 3)
    kwargs = {
        "count": (None, ny),
        "spacing": gap,
        "extent": (reach, None),
        "copy_at_end": (True, False),
    }
    body = Box(4, 3, 2).rectangular_pattern(**kwargs).to_ir()
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.rectangular_pattern(seed, **kwargs)
    ir = sketch.to_ir()
    for model in (ModelIR((body,)), ModelIR((ir,))):
        assert {p.name: p.unit for p in model.parameters} == {
            "gap_mm": "mm",
            "reach_mm": "mm",
            "ny_count": "",
        }
    for command in (
        ShapeTranslator().translate_shape(body)[-1].command,
        translate_pattern(ir.patterns[0]),
    ):
        assert command.params["count2"] == "ny_count"
        assert command.params["spacing2"] == "gap_mm"
        assert "count" not in command.params and "count1" not in command.params
    with Sketch() as legacy:
        seed = Circle2D(d=4)
        legacy.rectangular_pattern(seed, count=(3, 2), spacing=gap)
    assert "spacing2" not in translate_pattern(legacy.to_ir().patterns[0]).params


@pytest.mark.verifies(
    "VER-PAT-RECTANGULAR-DISTANCES-IR", id="TEST-PAT-RECTANGULAR-DISTANCES-OMISSION"
)
def test_mixed_grid_original_and_omission():
    """Given: A centered reversed list and an end-aligned extent grid.
    When: Select physical index (1, 1) or the original (2, 3).
    Then: Map the omission to logical slot seven and refuse original omission.
    """
    kwargs = {
        "count": (4, None),
        "spacing": (None, 20),
        "spacing_list": ([12, 18], None),
        "extent": (None, 55),
        "copy_at_end": (False, True),
        "alignment": ("center", "end"),
        "reversed": (True, False),
    }
    stock = Box(240, 240, 8)
    tool = Cylinder(d=2, h=20)
    plate = stock - tool
    result = plate.rectangular_pattern(tool, suppress=[(1, 1)], **kwargs)
    command = ShapeTranslator().translate_shape(result.to_ir())[-1].command
    assert command.params["skip"] == [7]
    with pytest.raises(ForgeError):
        plate.rectangular_pattern(tool, suppress=[(2, 3)], **kwargs)
    with Sketch() as sketch:
        seed = Circle2D(d=2)
        sketch.rectangular_pattern(seed, suppress=[(1, 1)], **kwargs)
        with pytest.raises(ForgeError):
            sketch.rectangular_pattern(seed, suppress=[(2, 3)], **kwargs)
    grid = translate_pattern(sketch.to_ir().patterns[0]).grid
    assert grid is not None and grid.suppress == ((1, 1),)


@pytest.mark.verifies(
    "VER-PAT-RECTANGULAR-DISTANCES-IR", id="TEST-PAT-RECTANGULAR-DISTANCES-LIMIT"
)
def test_exact_rectangular_product_limit():
    """Given: Two derived directions with exactly 500 initial positions.
    When: Omit the count tuple and include the exact endpoints.
    Then: Retain both derived counts without emitting authored count fields.
    """
    kwargs = {
        "spacing": (2, 10),
        "extent": (47, 189),
        "copy_at_end": True,
    }
    body = Box(1, 1, 1).rectangular_pattern(**kwargs).to_ir()
    with Sketch() as sketch:
        seed = Circle2D(d=1)
        sketch.rectangular_pattern(seed, **kwargs)
    row = sketch.to_ir().patterns[0]
    assert body.geometry.initial_counts == row.initial_shape == (25, 20)
    for command in (
        ShapeTranslator().translate_shape(body)[-1].command,
        translate_pattern(row),
    ):
        assert "count" not in command.params
        assert "count1" not in command.params
        assert "count2" not in command.params
        assert command.params["copy_at_end1"] is True
        assert command.params["copy_at_end2"] is True


def test_second_axis_refuses_ambiguous_station_binding():
    """Given: Two second-axis stations within the observation tolerance.
    When: Match the measured circle centers.
    Then: Refuse an ambiguous identity rather than pick the first match.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=1)
        sketch.rectangular_pattern(
            seed,
            count=(1, 2),
            spacing=(10, None),
            spacing_list=(None, [0.0000005]),
        )
    grid = translate_pattern(sketch.to_ir().patterns[0]).grid
    assert grid is not None
    curves = [
        {"id": "seed", "type": "circle", "center_at": [0, 0]},
        {"id": "copy", "type": "circle", "center_at": [0, 0.0000005]},
    ]
    with pytest.raises(ForgeError, match="one authored station"):
        grid.resolve("seed", ("seed", "copy"), {"curves": curves})

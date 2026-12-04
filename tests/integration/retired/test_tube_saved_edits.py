"""Exhaustive saved-edit matrices not repeated in the primary public gate."""

import math

import pytest
from tube_geometry import tube_volume

from forge import Anchor, Axis, OvalTube, Parameter, Tube
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("axis", [Axis.X, Axis.Y])
def test_native_round_tube_axis_anchor_and_saved_edits(axis, native_case, native_query):
    """Verify public Tube placement and retained symbolic dimensions.

    Given: A 40 mm diameter, 30 mm long, 2 mm wall Tube on X or Y,
           with the FRONT_TOP_RIGHT anchor.
    When: Forge executes it, saves it and edits the three parameters.
    Then: The anchor stays at the origin and axis bounds/annular volume
          follow both the initial and edited dimensions.
    """
    output, command = native_case("tube_axis_" + axis.value)
    shape = Tube(
        d=Parameter("diameter_mm", 40),
        wall=Parameter("wall_mm", 2),
        h=Parameter("height_mm", 30),
        axis=axis,
        anchor=Anchor.FRONT_TOP_RIGHT,
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        (initial,) = forge.measure()
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value in (("diameter_mm", 44), ("height_mm", 36), ("wall_mm", 3)):
            response = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        (edited,) = fresh.measure()
        fresh.save(output / "edited.sc")

    for body, (diameter, height, wall) in zip(
        (initial, edited), ((40, 30, 2), (44, 36, 3)), strict=True
    ):
        sizes = [diameter] * 3
        sizes["XYZ".index(axis.value)] = height
        assert body.closed
        assert body.minimum == pytest.approx((-sizes[0], 0, -sizes[2]))
        assert body.maximum == pytest.approx((0, sizes[1], 0))
        assert body.volume_mm3 == pytest.approx(
            math.pi * ((diameter / 2) ** 2 - (diameter / 2 - wall) ** 2) * height
        )


@pytest.mark.parametrize("case", ["tube_oval"])
def test_native_tube_noncentral_anchor_and_saved_edits(case, native_case, native_query):
    """Verify the public OvalTube placement across its full native edit sequence.

    Given: A 60 x 40 x 30 mm hollow section, wall 2 mm, noncentral anchor.
    When: Forge executes it, saves, reopens and changes all four dimensions.
    Then: The FRONT_TOP_RIGHT anchor remains fixed and both measured bounds
          and independently calculated wall volume follow the new dimensions.
    """
    output, command = native_case(case + "_anchor")
    shape = OvalTube(
        Parameter("width_mm", 60),
        Parameter("depth_mm", 40),
        Parameter("wall_mm", 2),
        Parameter("height_mm", 30),
        anchor=Anchor.FRONT_TOP_RIGHT,
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        (initial,) = forge.measure()
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value in (
            ("width_mm", 64),
            ("depth_mm", 42),
            ("height_mm", 36),
            ("wall_mm", 3),
        ):
            response = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        (edited,) = fresh.measure()
        fresh.save(output / "edited.sc")

    for body, (width, depth, wall, height) in zip(
        (initial, edited), ((60, 40, 2, 30), (64, 42, 3, 36)), strict=True
    ):
        assert body.closed
        assert body.minimum == pytest.approx((-width, 0, -height), abs=1e-4)
        assert body.maximum == pytest.approx((0, depth, 0), abs=1e-4)
        assert body.volume_mm3 == pytest.approx(
            tube_volume(case, width, depth, wall, height)
        )

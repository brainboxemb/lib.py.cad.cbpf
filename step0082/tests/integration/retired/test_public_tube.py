"""Public tube helper collaboration, anchors and documented examples."""

import json
import math

import pytest
from tube_geometry import tube_volume

from forge import Anchor, Axis, OvalTube, Parameter, RectTube, Tube
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("case", ["tube_round", "tube_rect", "tube_oval"])
def test_documented_tube_family(
    case, native_case, snapshot_examples, write_model_evidence
):
    """Execute every published hollow-section example through Forge.

    Given: Round, rectangular and oval tube example source and expected IR.
    When: Forge loads and executes the documented source with SolidCraft.
    Then: Each closed body has its stated bounds, independent wall volume,
          one native shell command and saved model/preview evidence.
    """
    output, command = native_case(case)
    folder = snapshot_examples / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed
        width, depth = {
            "tube_round": (40, 40),
            "tube_rect": (80, 50),
            "tube_oval": (60, 40),
        }[case]
        assert body.minimum == pytest.approx((-width / 2, -depth / 2, -15))
        assert body.maximum == pytest.approx((width / 2, depth / 2, 15))
        assert body.volume_mm3 == pytest.approx(tube_volume(case, width, depth, 2, 30))
        commands = [item.to_dict()["command"] for item in backend.last_commands]
        assert commands.count("solid.shell") == 1
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    write_model_evidence(output, model, result, body, backend)


@pytest.mark.parametrize(
    ("axis", "saved_edits"),
    [(Axis.X, False), (Axis.Y, False), (Axis.Z, True)],
    ids=["x-initial", "y-initial", "z-saved-edits"],
)
def test_native_round_tube_axis_anchor(axis, saved_edits, native_case, native_query):
    """Verify public Tube placement and retained symbolic dimensions.

    Given: A 40 mm diameter, 30 mm long, 2 mm wall Tube on X, Y or Z,
           with the FRONT_TOP_RIGHT anchor.
    When: Forge builds all three axes and reopens/edits the representative Z case.
    Then: Initial anchors, bounds and annular volumes are correct on each axis;
          Z retains these properties after the full saved parameter sequence.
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
    observations = [(initial, (40, 30, 2))]
    if saved_edits:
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
        observations.append((edited, (44, 36, 3)))

    for body, (diameter, height, wall) in observations:
        sizes = [diameter] * 3
        sizes["XYZ".index(axis.value)] = height
        assert body.closed
        assert body.minimum == pytest.approx((-sizes[0], 0, -sizes[2]))
        assert body.maximum == pytest.approx((0, sizes[1], 0))
        assert body.volume_mm3 == pytest.approx(
            math.pi * ((diameter / 2) ** 2 - (diameter / 2 - wall) ** 2) * height
        )


@pytest.mark.parametrize(
    ("case", "saved_edits"),
    [("tube_rect", True), ("tube_oval", False)],
    ids=["rect-saved-edits", "oval-initial"],
)
def test_native_tube_noncentral_anchor(case, saved_edits, native_case, native_query):
    """Verify public RectTube and OvalTube placement across native edits.

    Given: A 60 x 40 x 30 mm hollow section, wall 2 mm, noncentral anchor.
    When: Forge builds both shapes and reopens/edits the rectangular case.
    Then: Both have the correct anchored bounds and wall volume; the rectangle
          also retains its anchor and dimensions across the full saved edit.
    """
    output, command = native_case(case + "_anchor")
    factory = RectTube if case == "tube_rect" else OvalTube
    shape = factory(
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
    observations = [(initial, (60, 40, 2, 30))]
    if saved_edits:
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
        observations.append((edited, (64, 42, 3, 36)))

    for body, (width, depth, wall, height) in observations:
        assert body.closed
        assert body.minimum == pytest.approx((-width, 0, -height), abs=1e-4)
        assert body.maximum == pytest.approx((0, depth, 0), abs=1e-4)
        assert body.volume_mm3 == pytest.approx(
            tube_volume(case, width, depth, wall, height)
        )

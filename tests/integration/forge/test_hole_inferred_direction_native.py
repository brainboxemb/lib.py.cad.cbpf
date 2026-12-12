"""Drill actual plate faces without an explicit direction, including saved edits."""

import math

import pytest

from cbpf import Anchor, Box, Cylinder, ForgeError, Hole, Parameter, Vector
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize(
    ("rotation", "entry"),
    [(0, (0, 0, 5)), (0, (0, 0, -5)), (90, (5, 0, 0)), (90, (-5, 0, 0))],
)
@pytest.mark.verifies("VER-DRILL-NORMAL-NATIVE", id="TEST-DRILL-NORMAL-NATIVE")
def test_inward_native_normal(rotation, entry, native_case, forge_session):
    """Given: A plate and an entry on its actual planar face after rotation.
    When: Drill through all with direction omitted.
    Then: The plate loses one through-hole volume and the command targets Plate
          without direction or depth fields.
    """
    output, command = native_case(f"inferred_hole_{rotation}_{entry}")
    body = Box(60, 40, 10, name="Plate")
    if rotation:
        body = body.rotate(y=rotation)
    model = body + Hole(d=6, through_all=True).at(*entry)
    with forge_session(output, command) as (forge, backend):
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(24000 - math.pi * 9 * 10)
        params = backend.last_commands[-1].to_dict()["params"]
        assert "direction" not in params
        assert "depth" not in params
        assert params["targets"] == ["Plate"]
        assert not any(
            row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
            in ("view.pick", "expr.evaluate")
            for row in backend.trace
        )


@pytest.mark.parametrize("entry", [(0, 0, 20), (0, 0, 0), (0, 0, 5.0001)])
@pytest.mark.verifies("VER-DRILL-BAD-ENTRY-NATIVE", id="TEST-DRILL-BAD-ENTRY-NATIVE")
def test_undefined_or_ambiguous_native_normal_fails_closed(
    entry, native_case, forge_session
):
    """Given: An entry off the plate, inside it or just above it.
    When: Delegate a through-hole without an explicit direction.
    Then: SolidCraft refuses the request and leaves the plate unchanged.
    """
    output, command = native_case(f"inferred_hole_invalid_{entry}")
    body = Box(60, 40, 10, name="Plate")
    model = body + Hole(d=6, through_all=True).at(*entry)
    with forge_session(output, command) as (forge, backend):
        with pytest.raises(ForgeError) as caught:
            forge.execute(ModelIR((model.to_ir(),)))
        assert caught.value.phase == "backend_execution"
        assert caught.value.code == "BACKEND_COMMAND_FAILED"
        (plate,) = backend.measure()
        assert plate.name == "Plate" and plate.closed
        assert plate.volume_mm3 == pytest.approx(24000)


@pytest.mark.parametrize(
    ("entry", "fraction"),
    [
        pytest.param((30, 0, 5), 0.5, id="edge"),
        pytest.param((30, 20, 5), 0.25, id="corner"),
    ],
)
@pytest.mark.verifies("VER-DRILL-BOUNDARY", id="TEST-DRILL-BOUNDARY")
def test_boundary_entry(entry, fraction, native_case, forge_session):
    """Given: A plate with an entry at its top edge or corner.
    When: Drill through all with direction omitted.
    Then: The plate loses a half or quarter cylindrical bore.
    """
    output, command = native_case(f"inferred_boundary_{entry}")
    model = Box(60, 40, 10, name="Plate") + Hole(d=6).at(*entry)
    with forge_session(output, command) as (forge, backend):
        forge.execute(ModelIR((model.to_ir(),)))
        (plate,) = forge.measure()
        assert plate.closed and plate.name == "Plate"
        assert plate.volume_mm3 == pytest.approx(
            24000 - fraction * math.pi * 9 * 10, rel=0, abs=1e-5
        )
        params = backend.last_commands[-1].to_dict()["params"]
        assert params["targets"] == ["Plate"] and "direction" not in params


@pytest.mark.verifies("VER-DRILL-CURVED-ENTRY", id="TEST-DRILL-CURVED-ENTRY")
def test_curved_entry(native_case, forge_session):
    """Given: A radius-ten cylinder and a radius-three radial through-hole.
    When: Drill at the curved surface with direction omitted.
    Then: The closed receiver loses the intersecting-cylinder volume.
    """
    output, command = native_case("inferred_curved_entry")
    model = Cylinder(d=20, h=10, name="Plate") + Hole(d=6).at(10, 0, 0)
    # Integrate the intersecting circular sections using midpoint quadrature
    # after substituting y = 3*sin(theta), avoiding an endpoint singularity.
    count = 10000
    step = math.pi / (2 * count)
    removed = step * math.fsum(
        72 * math.cos(theta) ** 2 * math.sqrt(100 - 9 * math.sin(theta) ** 2)
        for theta in ((index + 0.5) * step for index in range(count))
    )
    with forge_session(output, command) as (forge, _):
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            1000 * math.pi - removed, rel=0, abs=1e-5
        )


@pytest.mark.parametrize("case", ["mouth", "rim"])
@pytest.mark.verifies("VER-DRILL-BORE-ENTRY", id="TEST-DRILL-BORE-ENTRY")
def test_existing_bore_entry(case, native_case, forge_session):
    """Given: A plate with a radius-four through-hole.
    When: Enlarge its mouth or drill a radius-three bore at its rim.
    Then: The closed plate has the calculated circular union removed.
    """
    output, command = native_case(f"inferred_bore_{case}")
    plate = Box(60, 40, 10, name="Plate")
    plate = plate + Hole(d=8, direction=Vector(0, 0, -1)).at(0, 0, 5)
    if case == "mouth":
        model = plate + Hole(d=10).at(0, 0, 5)
        area = 25 * math.pi
    else:
        model = plate + Hole(d=6).at(4, 0, 5)
        # Intersection of circles R=4, r=3, center distance=4.
        overlap = (
            16 * math.acos(23 / 32)
            + 9 * math.acos(3 / 8)
            - 0.5 * math.sqrt(3 * 5 * 3 * 11)
        )
        area = 25 * math.pi - overlap
    with forge_session(output, command) as (forge, _):
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            24000 - 10 * area, rel=0, abs=1e-5
        )


@pytest.mark.verifies("VER-DRILL-ABSOLUTE-EDIT", id="TEST-DRILL-ABSOLUTE-EDIT")
def test_symbolic_absolute_entry_keeps_native_expression_after_reopen(
    native_case, native_query, forge_session
):
    """Given: A through-hole with symbolic absolute entry on an anchored plate.
    When: Save, reopen and edit height and entry position.
    Then: The command retains the position expressions; edited volume and
          the measured 3 mm radius hole center at (10, 0) agree.
    """
    output, command = native_case("native_inferred_symbolic_entry")
    height = Parameter("height_mm", 10)
    x = Parameter("entry_x_mm", 5)
    plate = Box(60, 40, height, anchor=Anchor.BOTTOM, name="Plate")
    model = plate + Hole(r=3, through_all=True).at(x, 0, height)
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        forge.execute(ModelIR((model.to_ir(),)))
        params = backend.last_commands[-1].to_dict()["params"]
        assert params["position"] == ["entry_x_mm", 0, "height_mm"]
        assert "direction" not in params
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(design.resolve())})
        for name, value in (("height_mm", 12), ("entry_x_mm", 10)):
            response = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        (body,) = fresh.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx((60 * 40 - math.pi * 9) * 12)
        faces = native_query(reopened, "model.faces", {"body": body.name})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(3)
        }
        assert centers == {(10, 0)}

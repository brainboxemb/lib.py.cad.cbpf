"""Forge integration: composite TOP selection, native joins and saved edits."""

import json
import math
from pathlib import Path

import pytest

from cbpf import Anchor, Box, ForgeError, Hole, Parameter
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"


def test_consumer_bolted_flange(native_case, native_query):
    """Given: A catalog-derived stepped flange with eight independent editable inputs.
    When: Build, save, reopen and cumulatively edit the public composite model.
    Then: Exact native join/holes, analytic geometry and every bore ray match.
    """
    output, command = native_case("consumer_bolted_flange")
    expected = json.loads((FIXTURES / "bolted_flange.expected.json").read_text())
    forge = Forge()
    model = forge.load_file_model(FIXTURES / "bolted_flange.py")
    assert len(model.objects) == 1
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    parameters = {name: row["value"] for name, row in expected["parameters"].items()}
    with forge:
        try:
            result = forge.execute(model)
            _verify(forge, backend, native_query, expected, parameters, expected)
            commands = [c.to_dict() for c in backend.last_commands]
            for command_name, count in expected["native_commands"].items():
                assert sum(c["command"] == command_name for c in commands) == count
            (align,) = [c for c in commands if c["command"] == "solid.align"]
            (combine,) = [c for c in commands if c["command"] == "solid.combine"]
            (pattern,) = [
                c for c in commands if c["command"] == "solid.pattern.circular"
            ]
            assert len(pattern["params"]["features"]) == 1
            assert "bodies" not in pattern["params"]
            assert combine["params"]["operation"] == "join"
            assert combine["params"]["target"] == align["params"]["to_frame"]["body"]
            assert combine["params"]["tools"] == align["params"]["bodies"]
            assert combine["params"]["keep_tools"] is False
            holes = [c for c in commands if c["command"] == "solid.hole"]
            assert all("depth" not in hole["params"] for hole in holes)
            assert all("sketch" in hole["params"] for hole in holes)
            assert len(result.created_sketches) == 2
            frame = native_query(
                backend, "sketch.inspect", {"sketch": result.created_sketches[-1]}
            )["plane"]
            assert frame["origin"] == pytest.approx((0, 0, 26))
            forge.save(design)
            forge.screenshot(output / "preview.png")
            (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
            (output / "commands.json").write_text(json.dumps(commands, indent=2))
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            native_query(reopened, "doc.open", {"path": str(design)})
            _verify(fresh, reopened, native_query, expected, parameters, expected)
            for edit in expected["edits"]:
                response = native_query(
                    reopened,
                    "parameters.change",
                    {"name": edit["name"], "expression": edit["value"]},
                )
                assert response["errors"] == [], (edit["name"], response)
                parameters[edit["name"]] = edit["value"]
                _verify(fresh, reopened, native_query, edit, parameters, expected)
            fresh.save(output / "edited.sc")
            fresh.screenshot(output / "edited.png")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def test_composite_top_generic_stepped_box(native_case):
    """Given: A 60 by 40 plate joined to a raised 20 by 20 box.
    When: Drill through the composite's actual highest TOP datum.
    Then: One closed body reaches Z=18 and loses the analytic bore volume.
    """
    output, command = native_case("composite_top_stepped_box")
    plate = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    stepped = plate + Box(20, 20, 8).at(z=14)
    model = stepped + Hole(d=4).on(stepped.top)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed
        assert body.maximum == pytest.approx((30, 20, 18))
        assert body.volume_mm3 == pytest.approx(27200 - math.pi * 4 * 18)


@pytest.mark.verifies("VER-SHAPE-TOP-AMBIGUITY", id="TEST-SHAPE-TOP-AMBIGUITY")
def test_composite_top_equal_height_is_ambiguous(native_case):
    """Given: Two separate raised regions at the same highest elevation.
    When: Use the composite TOP as a hole attachment.
    Then: SolidCraft execution rejects the ambiguous support face.
    """
    output, command = native_case("composite_top_tie")
    plate = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    stepped = plate + Box(12, 12, 8).at(x=-15, z=14)
    stepped = stepped + Box(12, 12, 8).at(x=15, z=14)
    model = stepped + Hole(d=4).on(stepped.top)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((model.to_ir(),)))
    assert caught.value.code == "AMBIGUOUS_FACE"
    assert caught.value.phase == "backend_execution"


@pytest.mark.verifies(
    "VER-SHAPE-TOP-OFFSET-EDIT", id="TEST-SHAPE-TOP-OFFSET-EDIT"
)
def test_composite_top_symbolic_offset_after_join(native_case, native_query):
    """Given: A stepped plate and a child joined at a named TOP offset.
    When: Save, reopen and change the offset from +2 to -2 mm.
    Then: The closed body and exact top-face centroid follow the saved parameter.
    """
    output, command = native_case("composite_top_offset")
    plate = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    stepped = plate + Box(20, 20, 8).at(z=14)
    child = Box(8, 6, 4).on(stepped.top, x=Parameter("offset_mm", 2))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        forge.execute(ModelIR(((stepped + child).to_ir(),)))
        _verify_offset(forge, backend, native_query, 2)
        forge.save(design)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(design)})
        _verify_offset(fresh, reopened, native_query, 2)
        response = native_query(
            reopened, "parameters.change", {"name": "offset_mm", "expression": -2}
        )
        assert response["errors"] == []
        _verify_offset(fresh, reopened, native_query, -2)


@pytest.mark.verifies("VER-SHAPE-TOP-STEP", id="TEST-SHAPE-TOP-STEP")
def test_relative_stepped_box_with_through_hole(native_case, native_query):
    """Given: A bottom-anchored base and an upper Box placed on its top.
    When: Join the boxes and drill a centered through hole on the joined top.
    Then: Bounds, volume, highest planar face and cylindrical wall agree.
    """
    output, command = native_case("relative_stepped_box")
    base = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    upper = Box(20, 20, 8).on(base.top)
    joined = base + upper
    model = joined + Hole(d=4).on(joined.top)
    assert upper.bottom.frame().point == (0, 0, 10)
    assert upper.top.frame().point == (0, 0, 18)
    assert upper.bottom.frame().z == (0, 0, -1)
    assert base.top.frame().z == (0, 0, 1)

    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed
        assert body.minimum == pytest.approx((-30, -20, 0))
        assert body.maximum == pytest.approx((30, 20, 18))
        assert body.volume_mm3 == pytest.approx(27200 - 72 * math.pi)

        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        top = [
            face
            for face in faces
            if face["plane_normal"] == pytest.approx((0, 0, 1))
            and face["point"][2] == pytest.approx(18)
        ]
        assert len(top) == 1
        assert top[0]["area"] == pytest.approx(400 - 4 * math.pi)
        walls = [face for face in faces if face.get("cylinder")]
        assert walls
        for wall in walls:
            cylinder = wall["cylinder"]
            assert cylinder["radius"] == pytest.approx(2)
            assert cylinder["origin"][:2] == pytest.approx((0, 0))
            assert tuple(map(abs, cylinder["axis"])) == pytest.approx((0, 0, 1))
        assert sum(wall["area"] for wall in walls) == pytest.approx(72 * math.pi)


def _verify_offset(forge, backend, native_query, offset):
    (body,) = forge.measure()
    assert body.closed
    assert body.maximum == pytest.approx((30, 20, 22))
    assert body.volume_mm3 == pytest.approx(27200 + 8 * 6 * 4)
    faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
    top = [
        face
        for face in faces
        if face["plane_normal"] == pytest.approx((0, 0, 1))
        and face["point"][2] == pytest.approx(22)
    ]
    assert len(top) == 1
    assert top[0]["area"] == pytest.approx(48)
    assert top[0]["centroid"] == pytest.approx((offset, 0, 22))


def _verify(forge, backend, native_query, expected, parameters, contract):
    result = native_query(backend, "parameters.list", {"filter": "user"})
    assert result["cycles"] == []
    table = {row["name"]: row for row in result["parameters"]}
    assert set(table) == set(parameters)
    for name, value in parameters.items():
        assert table[name]["value"] == pytest.approx(value)
        assert table[name]["unit"] == contract["parameters"][name]["unit"]
    (body,) = forge.measure()
    (wanted,) = expected["bodies"]
    tolerance = contract["tolerance_mm"]
    assert body.closed
    assert body.minimum == pytest.approx(wanted["minimum"], abs=tolerance, rel=0)
    assert body.maximum == pytest.approx(wanted["maximum"], abs=tolerance, rel=0)
    assert body.volume_mm3 == pytest.approx(
        wanted["volume_mm3"], abs=contract["tolerance_mm3"], rel=0
    )
    faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
    rays = []
    for wall in expected["cylindrical_walls"]:
        radius = wall["radius_mm"]
        center = wall["center_mm"]
        low, high = wall["z_interval_mm"]
        matches = [
            face
            for face in faces
            if face.get("cylinder")
            and face["cylinder"]["radius"]
            == pytest.approx(radius, abs=tolerance, rel=0)
            and face["cylinder"]["origin"][:2]
            == pytest.approx(center, abs=tolerance, rel=0)
            and tuple(map(abs, face["cylinder"]["axis"])) == pytest.approx((0, 0, 1))
        ]
        area = sum(face["area"] for face in matches)
        assert area == pytest.approx(2 * math.pi * radius * (high - low), abs=0.01)
        axial_center = (
            sum(face["area"] * face["centroid"][2] for face in matches) / area
        )
        assert axial_center == pytest.approx((low + high) / 2, abs=tolerance, rel=0)
        if wall.get("through", False):
            x, y = center
            rays.extend(
                [
                    {"origin": [x, y, high + 1], "dir": [0, 0, -1]},
                    {"origin": [x, y, low - 1], "dir": [0, 0, 1]},
                ]
            )
    # Every ray observes the same unchanged body state.
    if rays:
        result = native_query(
            backend,
            "view.pick",
            {"rays": rays, "bodies": [body.name], "clouds": False},
        )
        assert result["frame"] == "rays"
        assert not result.get("warnings")
        assert len(result["hits"]) == len(rays)
        for ray, hit in zip(rays, result["hits"], strict=True):
            assert hit is None, (ray, hit)

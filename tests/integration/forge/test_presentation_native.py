"""Public Forge qualification of physical and visual body properties."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import Anchor, Box, Cylinder, ForgeError, Parameter, feature
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("appearance_first", [False, True])
@pytest.mark.verifies("VER-PRES-BODY-NATIVE", id="TEST-PRES-BODY-NATIVE")
def test_public_final_body_presentation(appearance_first, native_case, native_query):
    """Given: Two bodies, one with both material and appearance in either order.
    When: Execute the model and inspect mass properties and appearance.
    Then: The cut volume, material, mass and RGB agree; the other body is distinct.
    """
    output, command = native_case(f"public_presentation_{appearance_first}")
    body = Box(20, 10, 10, name="Part") - Cylinder(d=4, h=20)
    if appearance_first:
        body = body.with_appearance("#B80D0A")
    body = body.with_material("PETG prototype", density_g_cm3=1.27, color="#30343B")
    if not appearance_first:
        body = body.with_appearance("#B80D0A")
    other = Box(10, 10, 10, name="Other").move(x=40)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((body.to_ir(), other.to_ir())))
        response = native_query(
            backend, "assembly.mass_properties", {"every_placement": True}
        )
        bodies = {
            item["name"]: item
            for occurrence in response["occurrences"]
            for item in occurrence["bodies"]
        }
        part = bodies["Part"]
        expected = 2000 - math.pi * 4 * 10
        assert part["volume_mm3"] == pytest.approx(expected)
        assert part["mass_kg"] == pytest.approx(expected * 1.27 / 1e6)
        assert part["material"] == "PETG prototype"
        assert bodies["Other"]["material"] != part["material"]
        look = native_query(backend, "appearance.list", {"body": "Part"})
        assert look["body"]["appearance"]["color"].upper() == "#B80D0A"
        forge.save(output / "model.sc")


@pytest.mark.verifies("VER-PRES-COPY-NATIVE", id="TEST-PRES-COPY-NATIVE")
def test_public_copy_material_reuse_and_saved_edit(native_case, native_query):
    """Given: A material-annotated source, colored copy and shared material.
    When: Execute, save, reopen and change the height parameter.
    Then: One material is created and each checked mass, volume and RGB is correct.
    """
    output, command = native_case("public_presentation_copy")
    original = Box(20, 10, Parameter("height_mm", 10), name="Original")
    original = original.with_material(
        "PETG prototype", density_g_cm3=1.27, color="#30343B"
    ).with_appearance("#B80D0A")
    copy = original.copy(name="Copy").move(x=40).with_appearance("#334455")
    other = Box(10, 10, 10, name="Other").move(x=80)
    other = other.with_material("petg PROTOTYPE", density_g_cm3=1.27, color="#30343B")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = ModelIR((original.to_ir(), copy.to_ir(), other.to_ir()))
    with forge:
        forge.execute(model)
        _check_body(native_query, backend, "Original", 2000, "#B80D0A")
        _check_body(native_query, backend, "Copy", 2000, "#334455")
        _check_body(native_query, backend, "Other", 1000, "#30343B")
        created = [
            c.to_dict()
            for c in backend.last_commands
            if c.to_dict()["command"] == "material.create"
        ]
        assert len(created) == 1
        forge.save(output / "model.sc")
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _check_body(native_query, reopened, "Original", 2000, "#B80D0A")
        _check_body(native_query, reopened, "Copy", 2000, "#334455")
        change = native_query(
            reopened, "parameters.change", {"name": "height_mm", "expression": 12}
        )
        assert change["errors"] == []
        _check_body(native_query, reopened, "Original", 2400, "#B80D0A")
        _check_body(native_query, reopened, "Copy", 2400, "#334455")
        fresh.save(output / "edited.sc")


@pytest.mark.verifies("VER-PRES-BODY-CONFLICT", id="TEST-PRES-BODY-CONFLICT")
def test_public_conflicting_materials_fail_before_geometry(native_case):
    """Given: Two bodies with equal material names but different densities.
    When: Execute the model through Forge.
    Then: Reject the conflict before recording any geometry or commands.
    """
    output, command = native_case("public_presentation_conflict")
    one = Box(10, 10, 10, name="One").with_material("PETG", density_g_cm3=1.27)
    two = Box(10, 10, 10, name="Two").with_material("petg", density_g_cm3=1.5)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        with pytest.raises(ForgeError, match="PETG|petg"):
            forge.execute(ModelIR((one.to_ir(), two.to_ir())))
        assert backend.measure() == ()
        assert backend.last_commands == ()


@pytest.mark.verifies("VER-PRES-BODY-EXAMPLE", id="TEST-PRES-BODY-EXAMPLE")
def test_public_presentation_documented_example(
    native_case, native_query, snapshot_examples
):
    """Given: The documented body presentation example.
    When: Load and execute it, inspect properties and save model evidence.
    Then: The exact Part name, volume, mass, material and RGB agree.
    """
    output, command = native_case("presentation")
    forge = Forge()
    model = forge.load_file_model(snapshot_examples / "presentation" / "model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        _check_body(native_query, backend, "Part", 1000, "#B80D0A")
        measured = forge.measure()
        assert result.created_bodies == ("Part",)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "commands": [c.to_dict() for c in backend.last_commands],
            },
            indent=2,
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in measured],
                "density_g_cm3": 1.27,
                "appearance": "#B80D0A",
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.verifies("VER-PRES-BODY-LINK", id="TEST-PRES-BODY-LINK")
def test_public_linked_component_presentation(native_case, native_query):
    """Given: One material-annotated component and two linked copies.
    When: Compile the source and execute the three occurrences.
    Then: One definition, two copies and three distinct bodies retain their properties.
    """
    output, command = native_case("public_presentation_linked")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    source = (
        "from cbpf import Box, Component\n"
        'with Component("Plate") as plate:\n'
        '    Box(20, 10, 5, name="Part").with_material(\n'
        '        "PETG prototype", density_g_cm3=1.27, color="#30343B"\n'
        '    ).with_appearance("#B80D0A")\n'
        "second = plate.copy()\n"
        "third = second.copy()\n"
    )
    model_file = output / "linked.py"
    model_file.write_text(source)
    model = forge.load_file_model(model_file)
    with forge:
        result = forge.execute(model)
        assert len(result.created_components) == 1
        assert len(result.created_occurrences) == 2
        response = native_query(
            backend, "assembly.mass_properties", {"every_placement": True}
        )
        bodies = [
            body
            for occurrence in response["occurrences"]
            for body in occurrence["bodies"]
        ]
        assert len(bodies) == 3
        assert len({body["name"] for body in bodies}) == 3
        for body in bodies:
            _check_body(native_query, backend, body["name"], 1000, "#B80D0A")
        forge.save(output / "model.sc")


def _check_body(query, backend, name, volume, color):
    response = query(backend, "assembly.mass_properties", {"every_placement": True})
    bodies = {
        item["name"]: item
        for occurrence in response["occurrences"]
        for item in occurrence["bodies"]
    }
    part = bodies[name]
    assert part["volume_mm3"] == pytest.approx(volume)
    assert part["mass_kg"] == pytest.approx(volume * 1.27 / 1e6)
    assert part["material"] == "PETG prototype"
    look = query(backend, "appearance.list", {"body": name})
    assert look["body"]["appearance"]["color"].upper() == color


def test_literal_placement_preserves_final_material_and_appearance(
    native_case, native_query
):
    """Given: Two annotated Boxes, one with an independently named creation.
    When: Replace an earlier material, position both and execute the model.
    Then: The final bounds, mass and appearance agree, with one material definition.
    """
    output, command = native_case("public_placed_presentation")
    ordinary = Box(20, 10, 5, name="Ordinary")
    with feature("Blank"):
        named = Box(20, 10, 5, name="Named")
    roots = []
    for shape, x in ((ordinary, 20), (named, 60)):
        moved = (
            shape.with_material("PETG prototype", density_g_cm3=1.5)
            .with_appearance("#B80D0A")
            .move(x=5)
        )
        final = moved.with_material(
            "PETG prototype", density_g_cm3=1.27, color="#30343B"
        ).at(x=x, z=10, anchor=Anchor.TOP)
        roots.append(final.to_ir())
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR(tuple(roots)))
        bodies = {body.name: body for body in forge.measure()}
        for name, x in (("Ordinary", 20), ("Named", 60)):
            body = bodies[name]
            assert body.minimum == pytest.approx((x - 10, -5, 5))
            assert body.maximum == pytest.approx((x + 10, 5, 10))
            _check_body(native_query, backend, name, 1000, "#B80D0A")
        material_commands = [
            item.to_dict()
            for item in backend.last_commands
            if item.to_dict()["command"] == "material.create"
        ]
        assert len(material_commands) == 1
        forge.save(output / "model.sc")

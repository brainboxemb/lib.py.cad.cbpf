"""Public Forge integration: ordinary imported fixed dimensions and saved edits."""

from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"


def test_imported_constants_native_pattern(native_case, native_query, monkeypatch):
    """Given: An imported ordinary Python helper with pitch, taper and grid.
    When: Build a native pattern, save, reopen and edit both input dimensions.
    Then: Only two editable parameters remain; counts and measured geometry
          follow independent expected values after each edit.
    """
    monkeypatch.syspath_prepend(str(FIXTURES))
    output, command = native_case("imported_constants")
    forge = Forge()
    model = forge.load_model(
        "from forge import Axis, Box\n"
        "from imported_constants_geometry import dimensions, PITCH_MM\n"
        "length_mm = 250\n"
        "key_height_mm = 5\n"
        "count, width, height = dimensions(length_mm, key_height_mm)\n"
        "model = Box(10, width, height).linear_pattern(\n"
        "    count=count, spacing=PITCH_MM, direction=Axis.X)\n"
    )
    assert {parameter.name for parameter in model.parameters} == {
        "length_mm",
        "key_height_mm",
    }
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        _verify(forge, backend, native_query, 2, 9, 12.5)
        forge.save(output / "model.sc")

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for length, key, count, width, height in (
            (354, 15, 3, 8, 17.75),
            (450, 8, 4, 8.4, 22.5),
            (250, 5, 2, 9, 12.5),
        ):
            for name, value in (("length_mm", length), ("key_height_mm", key)):
                changed = native_query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
            _verify(fresh, reopened, native_query, count, width, height)


def _verify(forge, backend, query, count, width, height):
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    assert {row["name"]: row["unit"] for row in table["parameters"]} == {
        "length_mm": "mm",
        "key_height_mm": "mm",
    }
    bodies = forge.measure()
    assert len(bodies) == count
    centers = set()
    for body in bodies:
        assert body.closed
        assert body.volume_mm3 == pytest.approx(10 * width * height)
        assert tuple(
            hi - lo for lo, hi in zip(body.minimum, body.maximum)
        ) == pytest.approx((10, width, height))
        centers.add(
            tuple(round((lo + hi) / 2, 6) for lo, hi in zip(body.minimum, body.maximum))
        )
    assert centers == {(i * 100, 0, 0) for i in range(count)}


@pytest.mark.parametrize(
    "fluent", [False, True, "qualified"], ids=["direct", "fluent", "qualified"]
)
def test_imported_component_root_saved_edits(
    native_case, forge_session, native_query, monkeypatch, fluent
):
    """Given: A reusable decorated component in an ordinary imported module.
    When: Apply presentation, save, reopen and edit both native dimensions.
    Then: Editable parameters, dependent geometry, density and RGB survive.
    """
    monkeypatch.syspath_prepend(str(FIXTURES))
    source = (
        "from forge import Material\n"
        "from imported_component_geometry import ImportedPart as Part\n"
        "PETG = Material('PETG prototype', density_g_cm3=1.27)\n"
    )
    if fluent == "qualified":
        source += (
            "import imported_component_geometry as geometry\n"
            "model = geometry.ImportedPart().with_material(PETG)\n"
            "model.with_appearance('#112233')\n"
        )
    elif fluent:
        source += "model = Part().with_material(PETG).with_appearance('#112233')\n"
    else:
        source += (
            "model = Part()\n"
            "model.with_material(PETG)\n"
            "model.with_appearance('#112233')\n"
        )
    output, command = native_case(f"imported_component_root_{fluent}")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="imported_root.py")
        assert {p.name: (p.unit, p.evaluate()) for p in model.parameters} == {
            "length_mm": ("mm", 10),
            "height_mm": ("mm", 5),
        }
        forge.execute(model)
        _verify_imported_root(forge, backend, native_query, 10, 5)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_imported_root(fresh, backend, native_query, 10, 5)
        for name, value, length, height in (
            ("length_mm", 12, 12, 5),
            ("height_mm", 7, 12, 7),
            ("length_mm", 10, 10, 7),
            ("height_mm", 5, 10, 5),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_imported_root(fresh, backend, native_query, length, height)


def _verify_imported_root(forge, backend, query, length, height):
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    assert {row["name"]: row["unit"] for row in table["parameters"]} == {
        "length_mm": "mm",
        "height_mm": "mm",
    }
    (body,) = forge.measure()
    volume = length**2 * height
    assert body.closed
    assert body.volume_mm3 == pytest.approx(volume)
    assert tuple(
        hi - lo for lo, hi in zip(body.minimum, body.maximum, strict=True)
    ) == pytest.approx((length, length / 2, height * 2))
    mass = query(backend, "assembly.mass_properties", {"every_placement": True})
    (properties,) = [
        item for occurrence in mass["occurrences"] for item in occurrence["bodies"]
    ]
    assert properties["material"] == "PETG prototype"
    assert properties["mass_kg"] == pytest.approx(volume * 1.27 / 1e6)
    appearance = query(backend, "appearance.list", {"body": properties["name"]})
    assert appearance["body"]["appearance"]["color"].upper() == "#112233"


@pytest.mark.parametrize("qualified", [False, True], ids=["direct", "qualified"])
def test_imported_function_root_saved_edits(
    native_case, forge_session, native_query, monkeypatch, qualified
):
    """Given: A model function imported by name or via a normal module.
    When: Save, reopen and edit its numeric default arguments natively.
    Then: The same two input names, units and dependent dimensions survive.
    """
    monkeypatch.syspath_prepend(str(FIXTURES))
    if qualified:
        source = (
            "import imported_component_geometry as geometry\n"
            "model = geometry.imported_box()\n"
        )
    else:
        source = (
            "from imported_component_geometry import imported_box\n"
            "model = imported_box()\n"
        )
    output, command = native_case(f"imported_function_root_{qualified}")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="imported_function.py")
        forge.execute(model)
        _verify_function_root(forge, backend, native_query, 10, 5)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_function_root(fresh, backend, native_query, 10, 5)
        for name, value, length, height in (
            ("length_mm", 12, 12, 5),
            ("height_mm", 7, 12, 7),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_function_root(fresh, backend, native_query, length, height)


def _verify_function_root(forge, backend, query, length, height):
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    assert {row["name"]: row["unit"] for row in table["parameters"]} == {
        "length_mm": "mm",
        "height_mm": "mm",
    }
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(length**2 * height)
    assert tuple(
        hi - lo for lo, hi in zip(body.minimum, body.maximum, strict=True)
    ) == pytest.approx((length, length / 2, height * 2))

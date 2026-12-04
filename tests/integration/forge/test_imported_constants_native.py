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

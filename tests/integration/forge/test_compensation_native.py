"""Native geometry and saved edits for documented scalar compensation."""

import json
from dataclasses import asdict

import pytest


@pytest.mark.verifies("VER-COMPENSATION-SC-NATIVE", id="TEST-COMPENSATION-SC-NATIVE")
def test_compensation_native_saved_edits(
    native_case, forge_session, native_session, native_query, snapshot_examples
):
    """Given: One nominal dimension and separate fixed and bounded corrections.
    When: Build, save, reopen and edit through both clamp thresholds.
    Then: The same native body retains independent bounds, volume and one input.
    """
    output, command = native_case("dimensional_compensation")
    folder = snapshot_examples / "dimensional_compensation"
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
        result = forge.execute(model)
        assert not result.simulated
        before = _measure(backend, 10.3, 9.8)
        _check_input(backend, native_query, 10)
        forge.save(design)
        forge.screenshot(output / "preview.png")
        commands = [item.to_dict() for item in backend.last_commands]
    edits = []
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _measure(backend, 10.3, 9.8)
        _check_input(backend, native_query, 10)
        for nominal, length, width in (
            (35, 35.35, 34.8),
            (60, 60.4, 59.8),
            (10, 10.3, 9.8),
        ):
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "nominal_mm", "expression": f"{nominal} mm"},
            )
            assert changed["errors"] == []
            edited = _measure(backend, length, width)
            assert edited.name == before.name
            _check_input(backend, native_query, nominal)
            edits.append({"nominal_mm": nominal, "body": asdict(edited)})
    for name, data in {
        "ir.json": model.to_dict(),
        "execution.json": {
            **asdict(result),
            "status": "passed",
            "commands": commands,
        },
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(before)],
            "edited": edits,
        },
    }.items():
        (output / name).write_text(json.dumps(data, indent=2))



@pytest.mark.verifies(
    "VER-COMPENSATION-PROPERTIES-NATIVE", id="TEST-COMPENSATION-PROPERTIES-NATIVE"
)
def test_component_profile_native(
    native_case, forge_session, native_session, native_query, snapshot_examples
):
    """Given: A standalone compensated component with material and appearance.
    When: Build the documented example, save, reopen, edit and restore nominal.
    Then: Inspect exact size, volume, material, appearance and editable input.
    """
    output, command = native_case("component_properties")
    folder = snapshot_examples / "component_properties"
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
        result = forge.execute(model)
        assert not result.simulated
        before = _profile_measure(backend, native_query, 10, 9.8)
        commands = [item.to_dict() for item in backend.last_commands]
        forge.save(design)
        forge.screenshot(output / "preview.png")
    edits = []
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _profile_measure(backend, native_query, 10, 9.8)
        for nominal, length in ((20, 19.8), (10, 9.8)):
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "diameter_mm", "expression": nominal},
            )
            assert changed["errors"] == []
            edited = _profile_measure(backend, native_query, nominal, length)
            edits.append({"diameter_mm": nominal, "body": asdict(edited)})
        backend.save(output / "restored.sc")
        native_query(backend, "doc.open", {"path": str(output / "restored.sc")})
        _profile_measure(backend, native_query, 10, 9.8)
    for name, data in {
        "ir.json": model.to_dict(),
        "execution.json": {
            **asdict(result),
            "status": "passed",
            "commands": commands,
        },
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(before)],
            "edited": edits,
        },
    }.items():
        (output / name).write_text(json.dumps(data, indent=2))


def _measure(backend, length, width):
    (body,) = backend.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-length / 2, -width / 2, -2), abs=1e-6)
    assert body.maximum == pytest.approx((length / 2, width / 2, 2), abs=1e-6)
    assert body.volume_mm3 == pytest.approx(length * width * 4)
    return body


def _check_input(backend, query, nominal):
    response = query(backend, "parameters.list", {"filter": "user"})
    assert response["cycles"] == []
    (row,) = response["parameters"]
    assert row["name"] == "nominal_mm"
    assert row["unit"] == "mm"
    assert row["value"] == pytest.approx(nominal)


def _profile_measure(backend, query, nominal, length):
    body = _measure(backend, length, 6)
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    (row,) = table["parameters"]
    assert row["name"] == "diameter_mm"
    assert row["value"] == pytest.approx(nominal)
    mass = query(backend, "assembly.mass_properties", {"every_placement": True})
    (physical,) = [
        item for occurrence in mass["occurrences"] for item in occurrence["bodies"]
    ]
    assert physical["material"] == "PETG"
    assert physical["density_g_cm3"] == pytest.approx(1.27)
    assert physical["mass_kg"] == pytest.approx(length * 6 * 4 * 1.27 / 1e6)
    look = query(backend, "appearance.list", {"body": physical["name"]})
    assert look["body"]["appearance"]["color"].upper() == "#404040"
    return body

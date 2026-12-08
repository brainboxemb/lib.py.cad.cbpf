"""Native geometry and saved edits for documented scalar compensation."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import ForgeError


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


@pytest.mark.verifies("VER-COMPENSATION-PIN-SOCKET", id="TEST-COMPENSATION-PIN-SOCKET")
def test_pin_socket_clearance(
    native_case, forge_session, native_session, native_query, snapshot_examples
):
    """Given: A nominal pin and socket with separate functional/process corrections.
    When: Execute, save, reopen and edit the nominal.
    Then: Measured bore and pin diameters yield the intended single gap budget.
    """
    output, command = native_case("compensated_pin_socket")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(
            snapshot_examples / "compensated_pin_socket" / "model.py"
        )
        result = forge.execute(model)
        before = _pin_socket_measure(backend, native_query, 10)
        _check_named_input(backend, native_query, "diameter_mm", 10)
        commands = [item.to_dict() for item in backend.last_commands]
        forge.save(design)
        forge.screenshot(output / "preview.png")
    edits = []
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _pin_socket_measure(backend, native_query, 10)
        for nominal in (12, 10):
            response = native_query(
                backend,
                "parameters.change",
                {"name": "diameter_mm", "expression": nominal},
            )
            assert response["errors"] == []
            _check_named_input(backend, native_query, "diameter_mm", nominal)
            bodies = _pin_socket_measure(backend, native_query, nominal)
            edits.append(
                {"diameter_mm": nominal, "bodies": [asdict(b) for b in bodies]}
            )
    _write_joiner_evidence(output, model, result, commands, before, edits)


@pytest.mark.verifies("VER-COMPENSATION-DOVETAIL", id="TEST-COMPENSATION-DOVETAIL")
def test_dovetail_perpendicular_clearance(
    native_case, forge_session, native_session, native_query, snapshot_examples
):
    """Given: A symmetric straight-flank rail and mating groove.
    When: Change the required normal gap in the saved native model.
    Then: Both actual flank planes move by that distance, not just X width.
    """
    output, command = native_case("compensated_dovetail")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(
            snapshot_examples / "compensated_dovetail" / "model.py"
        )
        result = forge.execute(model)
        before = _dovetail_measure(backend, native_query, 0.2)
        _check_named_input(backend, native_query, "clearance_mm", 0.2)
        commands = [item.to_dict() for item in backend.last_commands]
        forge.save(design)
        forge.screenshot(output / "preview.png")
    edits = []
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _dovetail_measure(backend, native_query, 0.2)
        for clearance in (0, 0.4, 0.2):
            response = native_query(
                backend,
                "parameters.change",
                {"name": "clearance_mm", "expression": clearance},
            )
            assert response["errors"] == []
            _check_named_input(backend, native_query, "clearance_mm", clearance)
            bodies = _dovetail_measure(backend, native_query, clearance)
            edits.append(
                {"clearance_mm": clearance, "bodies": [asdict(b) for b in bodies]}
            )
    _write_joiner_evidence(output, model, result, commands, before, edits)


@pytest.mark.verifies(
    "VER-COMPENSATION-INVALID-EDIT", id="TEST-COMPENSATION-INVALID-EDIT"
)
def test_compensation_invalid_native_edit(native_case, forge_session):
    """Given: A positive nominal and an initially valid compensated width.
    When: A parameter edit reduces the compensated width to zero.
    Then: Reject execution and invalidate measurement and save.
    """
    output, command = native_case("compensation_invalid_edit")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(
            "from cbpf import Box, Compensation, shrink\n"
            "nominal_mm = 10\n"
            "model = Box(shrink(nominal_mm, Compensation(fixed=0.1)), 6, 4)"
            ".set(nominal_mm=0.2)\n",
            filename="invalid_edit.py",
        )
        with pytest.raises(ForgeError):
            forge.execute(model)
        with pytest.raises(ForgeError, match="invalidated"):
            backend.measure()
        with pytest.raises(ForgeError, match="invalidated"):
            backend.save(output / "invalid.sc")
        assert not (output / "invalid.sc").exists()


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


def _check_named_input(backend, query, name, value):
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    (row,) = table["parameters"]
    assert row["name"] == name and row["unit"] == "mm"
    assert row["value"] == pytest.approx(value)


def _pin_socket_measure(backend, query, nominal):
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"Pin", "Socket"}
    pin, socket = bodies["Pin"], bodies["Socket"]
    assert pin.closed and socket.closed
    pin_d, bore_d = nominal - 0.1, nominal + 0.5
    assert pin.minimum == pytest.approx((-pin_d / 2, -pin_d / 2, -4))
    assert pin.maximum == pytest.approx((pin_d / 2, pin_d / 2, 4))
    assert socket.minimum == pytest.approx((20, -10, -4))
    assert socket.maximum == pytest.approx((40, 10, 4))
    assert pin.volume_mm3 == pytest.approx(math.pi * pin_d**2 * 2)
    assert socket.volume_mm3 == pytest.approx(3200 - math.pi * bore_d**2 * 2)
    faces = query(backend, "model.faces", {"body": "Socket"})["faces"]
    (bore,) = [face["cylinder"] for face in faces if face.get("cylinder")]
    assert bore["radius"] == pytest.approx(bore_d / 2)
    assert bore["radius"] - (pin.maximum[0] - pin.minimum[0]) / 2 == pytest.approx(0.3)
    return pin, socket


def _dovetail_measure(backend, query, clearance):
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"Rail", "Socket"}
    rail, socket = bodies["Rail"], bodies["Socket"]
    assert rail.closed and socket.closed
    assert rail.minimum == pytest.approx((-8, 0, 0), abs=1e-6)
    assert rail.maximum == pytest.approx((8, 8, 12), abs=1e-6)
    assert socket.minimum == pytest.approx((25, 0, 0), abs=1e-6)
    assert socket.maximum == pytest.approx((55, 10, 12), abs=1e-6)
    assert rail.volume_mm3 == pytest.approx(1152)
    assert socket.volume_mm3 == pytest.approx(
        (300 - 96 - 16 * clearance * math.sqrt(1.25)) * 12
    )
    # The independent plane oracle: x = +/- (4 + 0.5*y).
    # Read actual face centroid and normal, translating the socket back 40 mm.
    for sign in (-1, 1):
        for name, origin, gap in (("Rail", 0, 0), ("Socket", 40, clearance)):
            faces = query(backend, "model.faces", {"body": name})["faces"]
            (flank,) = [
                face
                for face in faces
                if face.get("plane_normal")
                and abs(face["plane_normal"][0]) > 1e-6
                and abs(face["plane_normal"][1]) > 1e-6
                and sign * (face["centroid"][0] - origin) > 0
            ]
            normal = flank["plane_normal"]
            assert abs(normal[0]) == pytest.approx(1 / math.sqrt(1.25))
            assert abs(normal[1]) == pytest.approx(0.5 / math.sqrt(1.25))
            assert normal[2] == pytest.approx(0)
            x, y, _ = flank["centroid"]
            measured = (sign * (x - origin) - 0.5 * y - 4) / math.sqrt(1.25)
            assert measured == pytest.approx(gap, abs=1e-6)
    return rail, socket


def _write_joiner_evidence(output, model, result, commands, before, edits):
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
            "bodies": [asdict(body) for body in before],
            "edited": edits,
        },
    }.items():
        (output / name).write_text(json.dumps(data, indent=2))

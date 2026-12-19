"""Native sheet creation and saved-document edit evidence."""

import pytest
import yaml

from cbpf import Parameter, Plane, Rectangle2D, Sketch
from cbpf.ir import ModelIR


@pytest.mark.verifies("VER-SC-SHEET-BLANK-EDIT", id="TEST-SC-SHEET-BLANK-EDIT")
def test_sheet_blank_saved_edit(native_case, forge_session, native_query):
    """Given: A closed 80 by 40 sheet blank with editable thickness.
    When: Save, reopen, change thickness and restore the original value.
    Then: Actual sheet thickness, flat geometry and solid volume follow it.
    """
    thickness = Parameter("thickness_mm", 2)
    with Sketch("Blank") as blank:
        Rectangle2D(80, 40)
    shape = blank.sheet_metal(thickness=thickness, bend_radius=2, k_factor=0.44)
    output, command = native_case("sheet_blank_saved_edit")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert len(result.created_bodies) == 1
        name = result.created_bodies[0]
        commands = [c.to_dict() for c in backend.last_commands]
        (rule,) = [
            c["params"] for c in commands if c["command"] == "sheet.manage_rules"
        ]
        assert rule["thickness"] == "thickness_mm"
        (flange,) = [c["params"] for c in commands if c["command"] == "sheet.flange"]
        assert flange["type"] == "base"
        assert flange["rule"] == "Forge Sheet"
        assert not any(c["command"] == "solid.extrude" for c in commands)
        _verify_blank(forge, backend, native_query, name, 2)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_blank(forge, backend, native_query, name, 2)
        for thickness in (3, 2):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "thickness_mm", "expression": thickness},
            )
            assert edit["errors"] == []
            _verify_blank(forge, backend, native_query, name, thickness)


@pytest.mark.verifies("VER-SC-SHEET-CONTOUR-EDIT", id="TEST-SC-SHEET-CONTOUR-EDIT")
def test_sheet_contour_saved_edit(native_case, forge_session, native_query):
    """Given: The pinned production line/tangent-arc/line contour.
    When: Create it natively and independently edit width and final height.
    Then: The formed sheet remains closed with the expected geometric deltas.
    """
    height = Parameter("end_height_mm", 30)
    width = Parameter("width_mm", 50)
    with Sketch("Contour", plane=Plane.XZ) as sketch:
        chain = sketch.chain(start=(0, 0))
        chain.line_to((35, 0)).tangent_arc_to((40, 5))
        chain.line_to((40, height))
        contour = chain.finish()
    shape = contour.contour_flange(
        distance=width, thickness=2.5, bend_radius=2.5, k_factor=0.44
    )
    output, command = native_case("sheet_contour_saved_edit")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((shape.to_ir(),)))
        assert len(result.created_bodies) == 1
        name = result.created_bodies[0]
        commands = [c.to_dict() for c in backend.last_commands]
        (flange,) = [c["params"] for c in commands if c["command"] == "sheet.flange"]
        assert flange["type"] == "contour"
        assert flange["distance"] == "width_mm"
        assert len(set(flange["curves"])) == 3
        assert flange["rule"] == "Forge Sheet"
        assert not any(c["command"] == "solid.extrude" for c in commands)
        initial = _verify_contour(forge, backend, native_query, name, 50)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        assert _verify_contour(forge, backend, native_query, name, 50) == (
            pytest.approx(initial)
        )
        for field, value, width, expected in (
            ("width_mm", 60, 60, initial * 60 / 50),
            ("end_height_mm", 35, 60, initial * 60 / 50 + 5 * 60 * 2.5),
            ("end_height_mm", 30, 60, initial * 60 / 50),
            ("width_mm", 50, 50, initial),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": field, "expression": value}
            )
            assert edit["errors"] == []
            assert _verify_contour(forge, backend, native_query, name, width) == (
                pytest.approx(expected, rel=1e-6)
            )


@pytest.mark.parametrize("case", ["sheet_blank", "sheet_contour"])
@pytest.mark.verifies("VER-SC-SHEET-EXAMPLE", id="TEST-SC-SHEET-EXAMPLE")
def test_documented_sheet_example(
    case,
    native_case,
    forge_session,
    native_query,
    snapshot_examples,
    write_model_evidence,
):
    """Given: The canonical executable blank or contour example.
    When: Load and execute its actual source.
    Then: Expected authored IR, native sheet geometry and evidence agree.
    """
    output, command = native_case(case)
    example = snapshot_examples / case
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(example / "model.py")
        assert model.to_dict() == yaml.safe_load(
            (example / "expected-ir.yml").read_text()
        )
        result = forge.execute(model)
        (name,) = result.created_bodies
        if case == "sheet_blank":
            _verify_blank(forge, backend, native_query, name, 2)
        else:
            _verify_contour(forge, backend, native_query, name, 50)
        (body,) = forge.measure()
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
        write_model_evidence(output, model, result, (body,), backend)


def _verify_blank(forge, backend, query, name, thickness):
    (body,) = forge.measure()
    assert body.name == name and body.closed
    assert body.volume_mm3 == pytest.approx(80 * 40 * thickness)
    assert sorted(b - a for a, b in zip(body.minimum, body.maximum)) == (
        pytest.approx([thickness, 40, 80])
    )
    measured = query(backend, "sheet.measure_body", {"body": name})
    assert measured["thickness_mm"] == pytest.approx(thickness)
    assert measured["bend_radii_mm"] == []
    flat = query(backend, "sheet.flat_pattern", {"body": name})
    assert flat["rule"] == "Forge Sheet"
    assert flat["thickness"] == pytest.approx(thickness)
    assert flat["k_factor"] == pytest.approx(0.44)
    assert flat["bends"] == []
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, 80])
    assert flat["flat_size_mm"][2] == pytest.approx(thickness)


def _verify_contour(forge, backend, query, name, width):
    (body,) = forge.measure()
    assert body.name == name and body.closed
    assert body.maximum[1] - body.minimum[1] == pytest.approx(width)
    measured = query(backend, "sheet.measure_body", {"body": name})
    assert measured["thickness_mm"] == pytest.approx(2.5)
    # Native schema: the contour arc carries its own radius, not the rule's.
    # This is intentionally a feasibility assertion, not accepted evidence.
    assert measured["bend_radii_mm"] == pytest.approx([5])
    flat = query(backend, "sheet.flat_pattern", {"body": name})
    assert flat["rule"] == "Forge Sheet"
    assert flat["thickness"] == pytest.approx(2.5)
    assert flat["k_factor"] == pytest.approx(0.44)
    return body.volume_mm3

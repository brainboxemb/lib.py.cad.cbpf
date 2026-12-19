"""Execute canonical public native sheet continuation examples."""

import math

import pytest
import yaml


@pytest.mark.parametrize("case", ["sheet_fold", "sheet_edge_flange"])
@pytest.mark.verifies(
    "VER-SC-SHEET-CONTINUATION-EXAMPLE", id="TEST-SC-SHEET-CONTINUATION-EXAMPLE"
)
def test_documented_sheet_continuation(
    case,
    native_case,
    forge_session,
    native_query,
    snapshot_examples,
    write_model_evidence,
):
    """Given: A canonical fold or flange example and independently authored IR.
    When: Load and execute the public model on the native runtime.
    Then: Its intent, closed body and manufacturing measurements agree.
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
        (body,) = forge.measure()
        assert body.name == name and body.closed
        developed = 80 if case == "sheet_fold" else 92 + 1.5 * math.pi
        assert body.volume_mm3 == pytest.approx(80 * developed, rel=1e-6)
        assert body.minimum == pytest.approx((-40, -20, 0), abs=1e-4)
        limit = 24 - 0.75 * math.pi
        maximum = (limit, 20, limit) if case == "sheet_fold" else (40, 20, 20)
        assert body.maximum == pytest.approx(maximum, abs=1e-4)
        flat = native_query(backend, "sheet.flat_pattern", {"body": name})
        assert flat["rule"] == "Forge Sheet"
        assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, developed])
        (bend,) = flat["bends"]
        assert abs(bend["angle_deg"]) == pytest.approx(90)
        assert bend["radius"] == pytest.approx(2)
        assert bend["allowance"] == pytest.approx(1.5 * math.pi)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
        write_model_evidence(output, model, result, (body,), backend)


@pytest.mark.parametrize("case", ["sheet_hem", "sheet_path_flange", "sheet_perforate"])
@pytest.mark.verifies(
    "VER-SC-SHEET-ADDITIONAL-EXAMPLE", id="TEST-SC-SHEET-ADDITIONAL-EXAMPLE"
)
def test_documented_additional_sheet_continuation(
    case,
    native_case,
    forge_session,
    native_query,
    snapshot_examples,
    write_model_evidence,
):
    """Given: A canonical sheet example and independent expected intent.
    When: Author and execute it against the native backend.
    Then: Preserve the native sheet and manufacturing geometry.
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
        (body,) = forge.measure()
        assert body.name == name and body.closed
        flat = native_query(backend, "sheet.flat_pattern", {"body": name})
        assert flat["rule"] == "Forge Sheet"
        assert flat["thickness"] == pytest.approx(2)
        if case == "sheet_perforate":
            (field,) = flat["perforations"]
            assert field["count"] == 15
            assert field["diameter"] == pytest.approx(5)
            assert field["open_area_mm2"] == pytest.approx(15 * math.pi * 2.5**2)
            assert body.volume_mm3 == pytest.approx(4800 - 30 * math.pi * 2.5**2)
            assert body.minimum == pytest.approx((-30, -20, 0), abs=1e-4)
            assert body.maximum == pytest.approx((30, 20, 2), abs=1e-4)
            assert (
                len(native_query(backend, "model.faces", {"body": name})["faces"]) == 6
            )
        else:
            hem = case == "sheet_hem"
            developed = 88 + 3 * math.pi if hem else 82 + 2 * math.pi
            assert body.volume_mm3 == pytest.approx(80 * developed, rel=1e-6)
            assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, developed])
            (bend,) = flat["bends"]
            assert abs(bend["angle_deg"]) == pytest.approx(180 if hem else 90)
            assert bend["radius"] == pytest.approx(2 if hem else 3)
            assert bend["allowance"] == pytest.approx(
                3 * math.pi if hem else 2 * math.pi
            )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
        write_model_evidence(output, model, result, (body,), backend)

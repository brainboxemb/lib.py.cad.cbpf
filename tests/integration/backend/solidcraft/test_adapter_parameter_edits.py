"""Native adapter proof for post-construction parameter batches."""

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.scalar import BinaryIR, LiteralIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-PARAM-SET-SC-NATIVE", id="TEST-PARAM-SET-SC-NATIVE")
@pytest.mark.parametrize("kind", ["literal", "symbolic", "component"])
def test_adapter_parameter_edit_save_reopen(
    kind, native_case, native_session, native_query, write_model_evidence
):
    """Given: A 250 mm construction length and a 27 mm width.
    When: Execute one post-construction native batch and reopen the saved part.
    Then: Exact dimensions, native inputs and later dependency edits persist.
    """
    output, command = native_case(f"model_set_{kind}")
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    width = ParameterIR("width_mm", LiteralIR(27), "mm")
    driver = ParameterIR("target_length_mm", LiteralIR(50), "mm")
    shape = Shape3DIR(BoxIR(length, width, 4))
    root = ComponentIR("Rail", (shape,)) if kind == "component" else shape
    value = driver if kind == "symbolic" else LiteralIR(50)
    edit = ParameterEditIR((("length_mm", value), ("width_mm", LiteralIR(30))))
    model = ModelIR((root,), parameter_edits=(edit,))
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        calls = [item.to_dict() for item in backend.last_commands]
        names = [item["command"] for item in calls]
        assert names.count("solid.box") == names.count("parameters.change") == 1
        assert names.index("solid.box") < names.index("parameters.change")
        declarations = {
            item["params"]["name"]: item["params"]["expression"]
            for item in calls
            if item["command"] == "parameters.add"
        }
        assert declarations["length_mm"] == 250
        body = _measure(backend, 50)
        rows = _parameters(backend, native_query)
        assert rows["length_mm"]["value"] == pytest.approx(50)
        assert rows["width_mm"]["value"] == pytest.approx(30)
        if kind == "symbolic":
            assert rows["length_mm"]["uses"] == ["target_length_mm"]
        backend.save(design)
        write_model_evidence(output, model, executed, (body,), backend)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _measure(backend, 50)
        rows = _parameters(backend, native_query)
        assert rows["length_mm"]["value"] == pytest.approx(50)
        target = "target_length_mm" if kind == "symbolic" else "length_mm"
        response = native_query(
            backend, "parameters.change", {"name": target, "expression": "80 mm"}
        )
        assert response["errors"] == []
        _measure(backend, 80)
        rows = _parameters(backend, native_query)
        assert rows["length_mm"]["value"] == pytest.approx(80)
        if kind == "symbolic":
            assert rows["length_mm"]["uses"] == ["target_length_mm"]


@pytest.mark.verifies("VER-PARAM-SET-SC-NATIVE", id="TEST-PARAM-SET-SC-MIXED-UNITS")
def test_mixed_unit_parameter_batch(native_case, native_session, native_query):
    """Given: A 25 cm length, 27 mm width and edit-only 3 cm driver.
    When: Apply dependent expressions together, save, reopen and edit the driver.
    Then: Dimensions, units and dependencies follow the final parameter graph.
    """
    output, command = native_case("mixed_unit_parameter_batch")
    length = ParameterIR("length_cm", LiteralIR(25), "cm")
    width = ParameterIR("width_mm", LiteralIR(27), "mm")
    driver = ParameterIR("driver_cm", LiteralIR(3), "cm")
    edit = ParameterEditIR(
        (("length_cm", BinaryIR("*", width, LiteralIR(2))), ("width_mm", driver))
    )
    model = ModelIR((Shape3DIR(BoxIR(length, width, 4)),), parameter_edits=(edit,))
    design = output / "model.sc"
    with native_session(output, command) as backend:
        backend.execute(model)
        names = [item.to_dict()["command"] for item in backend.last_commands]
        assert names.count("solid.box") == names.count("parameters.change") == 1
        assert names.index("solid.box") < names.index("parameters.change")
        _assert_mixed_unit_graph(backend, native_query, 30)
        backend.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _assert_mixed_unit_graph(backend, native_query, 30)
        response = native_query(
            backend, "parameters.change", {"name": "driver_cm", "expression": "4 cm"}
        )
        assert response["errors"] == []
        _assert_mixed_unit_graph(backend, native_query, 40)


def _assert_mixed_unit_graph(backend, query, width):
    _measure(backend, 2 * width, width)
    rows = _parameters(backend, query)
    assert set(rows) == {"length_cm", "width_mm", "driver_cm"}
    assert rows["length_cm"]["value"] == pytest.approx(2 * width)
    assert rows["width_mm"]["value"] == pytest.approx(width)
    assert rows["driver_cm"]["value"] == pytest.approx(width)
    assert rows["length_cm"]["unit"] == rows["driver_cm"]["unit"] == "cm"
    assert rows["width_mm"]["unit"] == "mm"
    assert rows["length_cm"]["uses"] == ["width_mm"]
    assert rows["width_mm"]["uses"] == ["driver_cm"]


@pytest.mark.verifies("VER-PARAM-SET-SC-FAILURE", id="TEST-PARAM-SET-SC-FAILURE")
def test_failed_parameter_edit_invalidates_output(native_case, native_session):
    """Given: A valid initial body and a zero-length edit.
    When: Native rebuild fails.
    Then: Do not expose a successful result, save or measure the failed state.
    """
    output, command = native_case("model_set_invalid")
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    model = ModelIR(
        (Shape3DIR(BoxIR(length, 27, 4)),),
        parameter_edits=(ParameterEditIR((("length_mm", LiteralIR(0)),)),),
    )
    with native_session(output, command) as backend:
        with pytest.raises(ForgeError):
            backend.execute(model)
        with pytest.raises(ForgeError, match="invalidated"):
            backend.measure()
        with pytest.raises(ForgeError, match="invalidated"):
            backend.save(output / "invalid.sc")
        assert not (output / "invalid.sc").exists()


def _parameters(backend, query):
    result = query(backend, "parameters.list", {"filter": "user"})
    assert result["cycles"] == []
    return {row["name"]: row for row in result["parameters"]}


def _measure(backend, length, width=30):
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(length * width * 4)
    assert body.minimum == pytest.approx((-length / 2, -width / 2, -2))
    assert body.maximum == pytest.approx((length / 2, width / 2, 2))
    return body

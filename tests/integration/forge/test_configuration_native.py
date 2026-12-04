"""Public configuration collaboration with native saved history."""

import math

import pytest


def test_public_configuration_saved_rows_and_drive(
    native_case, forge_session, native_session, native_query
):
    """Given: One final body with a named through cut and an independent drive.
    When: Build once, reopen, switch row and enable or disable the checkbox.
    Then: Native geometry and persisted configuration match analytic values.
    """
    output, command = native_case("public_configuration")
    source = """
from forge import BOTTOM, Box, Cylinder, Parameter, feature
size_mm = Parameter("size_mm", 80)
installed = Parameter("installed", 0, unit="")
body = Box(size_mm, 20, 4 + installed * 2, anchor=BOTTOM, name="Plate")
cutter = Cylinder(d=5, h=20)
with feature("panel_pin") as pin:
    body = body - cutter
body.configure(active="Medium", columns=(size_mm, installed, pin),
    rows={"Small": (60, 0, True), "Medium": (80, 0, True),
          "Large": (100, 0, False)}, drives={"Installed": (installed, 1)})
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="public_configuration.py")
        result = forge.execute(model)
        assert result.created_bodies == ("Plate",)
        _measure(backend, 80, 0, True)
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query = native_query
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        table = query(backend, "config.table", {})
        assert table["active"] == "Medium" and table["matches"]
        (rule,) = table["rules"]
        assert rule["name"] == "Installed" and not rule["enabled"]
        for row, size, installed, suppressed in (
            ("Small", 60, 0, True),
            ("Large", 100, 0, False),
            ("Large", 100, 1, False),
            ("Small", 60, 1, True),
            ("Medium", 80, 0, True),
        ):
            query(
                backend, "config.rule", {"rule": {**rule, "enabled": bool(installed)}}
            )
            result = query(backend, "config.activate", {"row": row})
            assert result["errors"] == [] and result["matches"]
            _measure(backend, size, installed, suppressed)
        backend.save(output / "restored.sc")


def _measure(backend, size, installed, suppressed):
    (body,) = backend.measure()
    height = 4 + installed * 2
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-size / 2, -10, 0))
    assert body.maximum == pytest.approx((size / 2, 10, height))
    area = size * 20 - (0 if suppressed else math.pi * 2.5**2)
    assert body.volume_mm3 == pytest.approx(area * height, abs=1e-5, rel=0)


def test_public_initial_suppression_of_native_hole(
    native_case, forge_session, native_session, native_query
):
    """Given: A face-relative native Hole with an initially suppressed feature.
    When: Build once, save/reopen, restore the hole and suppress it again.
    Then: The native history persists and the exact through-hole volume returns.
    """
    output, command = native_case("public_initial_suppression")
    source = """
from forge import BOTTOM, Box, Hole, feature
body = Box(80, 20, 4, anchor=BOTTOM, name="Plate")
with feature("panel_pin", suppressed=True):
    body = body + Hole(d=5, through_all=True).on(body.top)
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="public_initial_suppression.py")
        result = forge.execute(model)
        _measure(backend, 80, 0, True)
        (identity,) = result.created_features
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query = native_query
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _measure(backend, 80, 0, True)
        for suppressed in (False, True):
            response = query(
                backend,
                "timeline.suppress",
                {"feature": identity, "suppressed": suppressed},
            )
            assert response["feature"] == identity
            assert response["suppressed"] is suppressed
            assert not response.get("failing")
            _measure(backend, 80, 0, suppressed)
        backend.save(output / "restored.sc")


def test_component_configuration_targets_independent_child_definition(
    native_case, forge_session, native_session, native_query
):
    """Given: Two independent child definitions with the same authored cut name.
    When: Configure one child's cut through the completed parent.
    Then: Only that child's history changes, including after save/reopen.
    """
    output, command = native_case("component_configuration")
    source = """
from forge import BOTTOM, Box, Component, Cylinder, Parameter, feature
size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Left") as left:
        body = Box(size_mm, 20, 4, anchor=BOTTOM, name="LeftPlate")
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin", suppressed=True):
            body = body - cutter
    left.at(x=-100)
    with Component("Right") as right:
        body = Box(size_mm, 20, 4, anchor=BOTTOM, name="RightPlate")
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin", suppressed=True):
            body = body - cutter
    right.at(x=100)
model.configure(active="Medium", columns=(size_mm, model.child("Right").feature("panel_pin")),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="component_configuration.py")
        forge.execute(model)
        _measure_children(backend, 80, True)
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query = native_query
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        for row, size, suppressed in (
            ("Small", 60, True),
            ("Large", 100, False),
            ("Medium", 80, True),
        ):
            result = query(backend, "config.activate", {"row": row})
            assert result["errors"] == [] and result["matches"]
            _measure_children(backend, size, suppressed)
        backend.save(output / "restored.sc")


def _measure_children(backend, size, suppressed):
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"LeftPlate", "RightPlate"}
    for name, x in (("LeftPlate", -100), ("RightPlate", 100)):
        body = bodies[name]
        assert body.closed
        assert body.minimum == pytest.approx((x - size / 2, -10, 0))
        assert body.maximum == pytest.approx((x + size / 2, 10, 4))
        cut_area = math.pi * 2.5**2 if name == "RightPlate" and not suppressed else 0
        assert body.volume_mm3 == pytest.approx((size * 20 - cut_area) * 4)

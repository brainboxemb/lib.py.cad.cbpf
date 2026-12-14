"""Research plane split and positive fixed-participant scale on the pinned engine."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def _check_body(body, lo, hi, volume):
    assert body.closed
    assert body.minimum == pytest.approx(lo, abs=1e-5)
    assert body.maximum == pytest.approx(hi, abs=1e-5)
    assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)


def _root_inventory(backend, query):
    nodes = query(backend, "component.list", {})["components"]
    assert len(nodes) == 1 and nodes[0]["id"] == 0
    names = nodes[0]["bodies"]
    assert len(names) == len(set(names))
    return set(names)


def test_plane_split_conserves_material_across_saved_edits(
    native_case, native_session, native_query
):
    """Given: A closed asymmetric box and a separate witness.
    When: Split with an editable plane inside the box and edit both inputs.
    Then: Preserve the full material partition and exact feature ownership.
    """
    output, command = native_case("research_plane_split")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    model = ModelIR(
        (
            ShapeIR(
                BoxIR(20, 8, height),
                position=(10, 0, 0),
                anchor="bottom",
                name="Stock",
            ),
            ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel"),
        )
    )
    values = {"height_mm": 6, "split_mm": 7}
    feature = None

    def verify(backend):
        h, x = values["height_mm"], values["split_mm"]
        measured = {body.name: body for body in backend.measure()}
        assert len(measured) == 3
        assert _root_inventory(backend, native_query) == set(measured)
        _check_body(measured.pop("Sentinel"), (49, -1, 0), (51, 1, 2), 8)
        left, right = sorted(measured.values(), key=lambda item: item.minimum)
        _check_body(left, (0, -4, 0), (x, 4, h), x * 8 * h)
        _check_body(right, (x, -4, 0), (20, 4, h), (20 - x) * 8 * h)
        assert left.volume_mm3 + right.volume_mm3 == pytest.approx(160 * h)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )
        return set(measured)

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        before = _root_inventory(backend, native_query)
        assert before == {"Stock", "Sentinel"}
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [1, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        feature = reply.get("feature")
        assert type(feature) is int, reply
        after = verify(backend) | {"Sentinel"}
        assert set(reply.get("created_bodies", [])) == after - before
        assert set(reply.get("removed_bodies", [])) == before - after
        assert "Sentinel" not in reply.get("changed_bodies", [])
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("split_mm", 13),
            ("height_mm", 9),
            ("split_mm", 2),
            ("split_mm", 18),
            ("split_mm", 7),
            ("height_mm", 6),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("anisotropic", [False, True])
def test_fixed_scale_follows_symbolic_factors_and_source_height(
    anisotropic, native_case, native_session, native_query
):
    """Given: Two selected boxes and an unselected independent witness.
    When: Scale the selected bodies about an off-origin fixed point.
    Then: Bounds follow the affine map and volumes its determinant.
    """
    output, command = native_case(f"research_scale_{anisotropic}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    model = ModelIR(
        (
            ShapeIR(
                BoxIR(6, 4, height), position=(10, 5, 0), anchor="bottom", name="A"
            ),
            ShapeIR(
                BoxIR(4, 2, height), position=(30, -5, 0), anchor="bottom", name="B"
            ),
            ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 1), name="Sentinel"),
        )
    )
    origin = (1, 2, 0)
    values = {"height_mm": 6, "factor_x": 1.5, "factor_y": 0.75, "factor_z": 2}
    feature = None

    def verify(backend):
        h = values["height_mm"]
        factors = (
            (values["factor_x"], values["factor_y"], values["factor_z"])
            if anisotropic
            else (values["factor_x"],) * 3
        )

        def transform(point):
            return tuple(
                base + factor * (coord - base)
                for coord, base, factor in zip(point, origin, factors, strict=True)
            )

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"A", "B", "Sentinel"}
        assert _root_inventory(backend, native_query) == set(measured)
        _check_body(measured["Sentinel"], (99, -1, 0), (101, 1, 2), 8)
        for name, lo, hi, area in (
            ("A", (7, 3, 0), (13, 7, h), 24),
            ("B", (28, -6, 0), (32, -4, h), 8),
        ):
            _check_body(
                measured[name],
                transform(lo),
                transform(hi),
                area * h * math.prod(factors),
            )
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Resize"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        names = ("factor_x", "factor_y", "factor_z") if anisotropic else ("factor_x",)
        for key in names:
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": ""},
            )
        arguments = {"factors": list(names)} if anisotropic else {"factor": "factor_x"}
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["A", "B"],
                "origin": list(origin),
                "name": "Resize",
                **arguments,
            },
        )
        feature = reply.get("feature")
        assert type(feature) is int, reply
        assert set(reply.get("changed_bodies", [])) == {"A", "B"}
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    edits = [("factor_x", 2), ("height_mm", 9)]
    if anisotropic:
        edits += [("factor_y", 1.25), ("factor_z", 0.5)]
    edits += [("factor_x", 0.5), ("height_mm", 6), ("factor_x", 1.5)]
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.parametrize("outside", [-2, 22])
def test_split_plane_can_leave_and_reenter_material(
    outside, native_case, native_session, native_query
):
    """Given: A saved split of closed stock and an unrelated witness.
    When: Move the plane outside the stock, then back into its interior.
    Then: Test the one-to-two result transition without losing material.
    """
    output, command = native_case(f"research_split_absence_{outside}")
    design = output / "model.sc"
    stock = ShapeIR(
        BoxIR(20, 8, 6), position=(10, 0, 0), anchor="bottom", name="Stock"
    )
    sentinel = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((stock, sentinel))
    feature = None

    def verify(backend, x):
        measured = {body.name: body for body in backend.measure()}
        assert _root_inventory(backend, native_query) == set(measured)
        _check_body(measured.pop("Sentinel"), (49, -1, 0), (51, 1, 2), 8)
        remaining = sorted(measured.values(), key=lambda item: item.minimum)
        assert sum(body.volume_mm3 for body in remaining) == pytest.approx(960)
        if 0 < x < 20:
            left, right = remaining
            _check_body(left, (0, -4, 0), (x, 4, 6), x * 48)
            _check_body(right, (x, -4, 0), (20, 4, 6), (20 - x) * 48)
        else:
            (whole,) = remaining
            _check_body(whole, (0, -4, 0), (20, 4, 6), 960)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Partition"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "split_mm", "expression": 7, "unit": "mm"},
        )
        reply = native_query(
            backend,
            "solid.split_body",
            {
                "body": "Stock",
                "plane": {
                    "normal": [1, 0, 0],
                    "origin": {"x": "split_mm", "y": 0, "z": 0},
                },
                "name": "Partition",
            },
        )
        feature = reply.get("feature")
        assert type(feature) is int, reply
        verify(backend, 7)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 7)
        for x in (outside, 12, 7):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "split_mm", "expression": x},
            )
            assert edit["errors"] == [], (x, edit)
            verify(backend, x)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, x)

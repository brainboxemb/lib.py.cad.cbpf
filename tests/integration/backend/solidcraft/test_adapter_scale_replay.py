"""Measure editable scalar scale geometry and owner-local placement."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Move3DIR, ScaleIR


@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.parametrize("identity", [True, False])
@pytest.mark.verifies("VER-SC-SHAPE-SCALE-REPLAY", id="TEST-SCALE-REPLAY")
def test_scale_fixed_pivot_replay(
    uniform, identity, native_case, native_session, native_query
):
    """Given: Asymmetric translated stock and an unrelated witness.
    When: Apply scale and edit factor, height and position in the saved model.
    Then: Preserve exact affine geometry, material ownership and feature identity.
    """
    output, command = native_case(f"scale_replay_{uniform}_{identity}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    initial = 1 if identity else 1.5
    fx = ParameterIR("factor_n", LiteralIR(initial), "")
    fy = ParameterIR("fy_n", LiteralIR(1 if identity else 0.5), "")
    fz = ParameterIR("fz_n", LiteralIR(1 if identity else 2), "")
    values = {"height_mm": 6, "position_mm": 10, "factor_n": initial}
    if not uniform:
        values.update(fy_n=1 if identity else 0.5, fz_n=1 if identity else 2)
    pivot = (2, -1, 1)
    stock = Shape3DIR(
        BoxIR(6, 4, height), position=(0, 3, 0), anchor="bottom", name="Stock"
    )
    moved = Shape3DIR(Move3DIR(stock, (position, 0, 0)), name="Stock")
    scale = Shape3DIR(
        ScaleIR(moved, fx if uniform else (fx, fy, fz), pivot), name="Stock"
    )
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((witness, scale))

    def verify(backend):
        h, x, f = (values[key] for key in ("height_mm", "position_mm", "factor_n"))
        factors = (f, f, f) if uniform else (f, values["fy_n"], values["fz_n"])

        def transform(point):
            return tuple(
                o + s * (p - o) for o, s, p in zip(pivot, factors, point, strict=True)
            )

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(transform((x - 3, 1, 0)), abs=1e-5)
        assert body.maximum == pytest.approx(transform((x + 3, 5, h)), abs=1e-5)
        assert body.volume_mm3 == pytest.approx(24 * h * math.prod(factors))
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        observed = native_query(backend, "timeline.inspect", {"feature": feature})
        assert observed["id"] == feature and observed["name"] == feature_name

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"Stock", "Sentinel"}
        wire = [item.to_dict() for item in backend.last_commands]
        (args,) = [row["params"] for row in wire if row["command"] == "solid.scale"]
        expected = (
            {"factor": "factor_n"}
            if uniform
            else {"factors": ["factor_n", "fy_n", "fz_n"]}
        )
        assert args == {"bodies": ["Stock"], "origin": list(pivot), **expected}
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for invalid in (0, -1, 1e-9, 1e6):
            failed = native_query(
                backend,
                "parameters.change",
                {"name": "factor_n", "expression": invalid},
            )
            expected_error = (
                "scale factors must be positive"
                if invalid <= 0
                else "scale factors must be between 1e-9 and 1e6"
            )
            assert any(
                error["feature"] == feature_name and expected_error in error["error"]
                for error in failed["errors"]
            ), failed
            recovered = native_query(
                backend,
                "parameters.change",
                {"name": "factor_n", "expression": values["factor_n"]},
            )
            assert recovered["errors"] == [], recovered
            verify(backend)
        edits = [("factor_n", 2), ("height_mm", 9), ("position_mm", 15)]
        if not uniform:
            edits.extend((("fy_n", 1.25), ("fz_n", 0.5)))
        edits.extend((("factor_n", 0.75), ("factor_n", 1)))
        if not uniform:
            edits.extend((("fy_n", 1), ("fz_n", 1)))
        edits.extend((("position_mm", 10), ("height_mm", 6)))
        for key, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies("VER-SC-SHAPE-SCALE-REPLAY", id="TEST-SCALE-LINKED")
def test_scale_shared_definition_before_placement(
    native_case, native_session, native_query
):
    """Given: Two differently placed occurrences of one scaled box definition.
    When: Edit factors, stock height and one occurrence's position.
    Then: Both share the exact affine geometry without changing rigid poses.
    """
    output, command = native_case("scale_linked_adapter")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    fx = ParameterIR("fx_n", LiteralIR(2), "")
    fy = ParameterIR("fy_n", LiteralIR(0.5), "")
    fz = ParameterIR("fz_n", LiteralIR(1.5), "")
    offset = ParameterIR("offset_mm", LiteralIR(100), "mm")
    stock = Shape3DIR(
        BoxIR(6, 4, height), position=(10, 3, 0), anchor="bottom", name="Stock"
    )
    pivot = (1, 2, 0)
    root = Shape3DIR(ScaleIR(stock, (fx, fy, fz), pivot), name="Stock")
    part = ComponentIR("Part", (root,))
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (offset, 10, 0), (0, 0, 90)),
            linked,
            PlacementIR(linked, "at", (200, 20, 0), (0, 0, -90)),
        )
    )
    values = {"height_mm": 6, "fx_n": 2, "fy_n": 0.5, "fz_n": 1.5, "offset_mm": 100}

    def verify(backend):
        h, ox = values["height_mm"], values["offset_mm"]
        factors = tuple(values[key] for key in ("fx_n", "fy_n", "fz_n"))
        lo = tuple(
            o + s * (p - o) for o, s, p in zip(pivot, factors, (7, 1, 0), strict=True)
        )
        hi = tuple(
            o + s * (p - o) for o, s, p in zip(pivot, factors, (13, 5, h), strict=True)
        )
        volume = 24 * h * math.prod(factors)
        expected = [
            ((49, -1, 0), (51, 1, 2), 8),
            ((ox - hi[1], 10 + lo[0], lo[2]), (ox - lo[1], 10 + hi[0], hi[2]), volume),
            (
                (200 + lo[1], 20 - hi[0], lo[2]),
                (200 + hi[1], 20 - lo[0], hi[2]),
                volume,
            ),
        ]
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (minimum, maximum, amount) in zip(
            measured, sorted(expected), strict=True
        ):
            assert body.closed
            assert body.minimum == pytest.approx(minimum, abs=1e-5)
            assert body.maximum == pytest.approx(maximum, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(amount)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component]
        assert set(definition["bodies"]) == local_bodies
        occurrences = {item["id"]: item for item in definition["occurrences"]}
        assert set(occurrences) == {source_id, linked_id}
        assert occurrences[source_id]["transform"][3][:3] == pytest.approx((ox, 10, 0))
        assert occurrences[linked_id]["transform"][3][:3] == pytest.approx((200, 20, 0))
        observed = native_query(backend, "timeline.inspect", {"feature": feature})
        assert observed["id"] == feature and observed["name"] == feature_name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (copy,) = result.created_occurrences
        component, source_id = definition.component, definition.occurrence
        linked_id = copy.occurrence
        assert copy.component == component
        local_bodies = set(definition.bodies)
        assert len(local_bodies) == 1
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("fx_n", 0.75),
            ("height_mm", 9),
            ("fy_n", 1.25),
            ("offset_mm", 110),
            ("fz_n", 0.5),
            ("fx_n", 2),
            ("height_mm", 6),
            ("fy_n", 0.5),
            ("fz_n", 1.5),
            ("offset_mm", 100),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)

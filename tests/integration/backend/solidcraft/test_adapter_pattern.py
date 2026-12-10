"""SolidCraft body and cut patterns that remain editable at count one."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR


@pytest.mark.parametrize("kind", ["linear", "rectangular"])
@pytest.mark.parametrize("applied", [False, True])
@pytest.mark.verifies("VER-SOLPAT-COUNT-ONE-EDIT", id="TEST-SOLPAT-COUNT-ONE-EDIT")
def test_adapter_pattern_one_original_saved_edits(
    kind, applied, native_case, native_session, native_query
):
    """Keep a one-instance pattern editable without replacing its source.

    Given: A linear or rectangular pattern of one box or one drilled cut.
    When: Save, reopen and change the copy count from one to two and back.
    Then: Body count, cut centers, bounds, volume and pattern identity agree.
    """
    output, command = native_case(f"pattern_one_{kind}_{applied}")
    count = ParameterIR("copies_count", LiteralIR(1), "")
    if applied:
        base = ShapeIR(BoxIR(60, 40, 8), name="Plate")
        tool = ShapeIR(CylinderIR(4, 20), position=(-15, 0, 0))
        source = ShapeIR(BooleanIR(base, tool, "cut"))
    else:
        source = ShapeIR(BoxIR(10, 6, 4), name="Seed")
    if kind == "linear":
        pattern = BodyPatternIR(
            source,
            kind,
            (count,),
            (20,),
            (1, 0, 0),
            source_step=0 if applied else None,
        )
    else:
        pattern = BodyPatternIR(
            source,
            kind,
            (count, 1),
            (20, 20),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            source_step=0 if applied else None,
        )
    model = ModelIR((ShapeIR(pattern),))
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        (original,) = executed.created_bodies
        identity = executed.created_features[-1]
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        commands = [c.to_dict() for c in backend.last_commands]
        (native,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert native["count1"] == "copies_count"
        assert ("features" in native) is applied
        assert ("bodies" in native) is not applied
        _verify_pattern_one(backend, native_query, original, applied, 1)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_pattern_one(backend, native_query, original, applied, 1)
        for value in (2, 1):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "copies_count", "expression": value},
            )
            assert edit["errors"] == []
            _verify_pattern_one(backend, native_query, original, applied, value)
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["name"] == name
            saved = output / f"copies-{value}.sc"
            backend.save(saved)
            native_query(backend, "doc.open", {"path": str(saved)})
            _verify_pattern_one(backend, native_query, original, applied, value)


def _verify_pattern_one(backend, query, original, applied, count):
    bodies = backend.measure()
    if applied:
        (body,) = bodies
        assert body.name == original and body.closed
        assert body.minimum == pytest.approx((-30, -20, -4))
        assert body.maximum == pytest.approx((30, 20, 4))
        assert body.volume_mm3 == pytest.approx((60 * 40 - count * math.pi * 4) * 8)
        faces = query(backend, "model.faces", {"body": original})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == {(-15 + i * 20, 0) for i in range(count)}
    else:
        assert len(bodies) == count
        assert all(
            body.closed and body.volume_mm3 == pytest.approx(240) for body in bodies
        )
        assert sorted(tuple(body.minimum) for body in bodies) == [
            (-5 + i * 20, -3, -2) for i in range(count)
        ]
        seed = next(body for body in bodies if body.name == original)
        assert seed.minimum == pytest.approx((-5, -3, -2))
        assert seed.maximum == pytest.approx((5, 3, 2))

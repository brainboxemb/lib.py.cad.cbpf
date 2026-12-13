"""Research applied symbolic primitive placement and repeat for BusPrint."""

import math

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.cylinder import CylinderTranslator
from cbpf.backend.solidcraft.translators.primitives3d.sphere import SphereTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR, SphereIR
from cbpf.ir.scalar import LiteralIR, add_scalar, scale_scalar
from cbpf.shared.geometry import Anchor


@pytest.mark.parametrize("kind", ["cylinder", "sphere"])
def test_symbolic_primitive_repeat(kind, native_case, native_session, native_query):
    """Given: The BusPrint mounting station or drill relief geometry.
    When: Apply the actual symbolic primitive command and repeat its feature.
    Then: Length and width changes preserve material, stations and saved edits.
    """
    output, command = native_case(f"symbolic_primitive_repeat_{kind}")
    design = output / "model.sc"
    join = kind == "cylinder"
    length_name = "pcb_length_mm" if join else "length_mm"
    initial = 64 if join else 82
    length = ParameterIR(length_name, LiteralIR(initial), "mm")
    width = ParameterIR("width_mm", LiteralIR(25), "mm")
    stock = ShapeIR(
        BoxIR(add_scalar(length, 18) if join else length, width, 2),
        anchor=Anchor.BOTTOM,
        name="Plate",
    )
    if join:
        seed = CylinderTranslator().translate(
            CylinderIR(8, 2),
            (add_scalar(scale_scalar(length, -0.5), 4), -0.5, 3),
            "join",
            "Plate",
        )
        pitch = add_scalar(length, -8)
    else:
        seed = SphereTranslator().translate(
            SphereIR(1),
            (add_scalar(scale_scalar(length, 0.5), -6), scale_scalar(width, 0.5), -0.1),
            "cut",
            "Plate",
        )
        pitch = add_scalar(length, -12)

    def verify(backend, size, w):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        plate_length = size + 18 if join else size
        expected = plate_length * w * 2
        if join:
            expected += 2 * math.pi * 16 * 2
            xs = (-size / 2 + 4, size / 2 - 4)
            points = [(x, -0.5 + offset, 10) for x in xs for offset in (0, 5)]
            heights = [4, 2] * 2
        else:
            expected -= 4 * math.pi * 0.9**2 * (1 - 0.9 / 3) / 2
            xs = (-size / 2 + 6, size / 2 - 6)
            points = [
                (x + offset, sign * (w / 2 - 0.2), -5)
                for x in xs
                for sign in (-1, 1)
                for offset in (0, 1.2)
            ]
            heights = [-0.1 + math.sqrt(1 - 0.2**2), 0] * 4
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-plate_length / 2, -w / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx(
            (plate_length / 2, w / 2, 4 if join else 2), abs=1e-5
        )
        hits = native_query(
            backend,
            "view.pick",
            {"bodies": ["Plate"], "clouds": False,
             "rays": [
                 {"origin": list(point), "dir": [0, 0, -1 if join else 1]}
                 for point in points
             ]},
        )["hits"]
        assert len(hits) == len(points)
        for hit, (x, y, _), z in zip(hits, points, heights, strict=True):
            assert hit["point"] == pytest.approx((x, y, z), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock,)))
        request = seed.to_dict()
        observed = native_query(backend, request["command"], request["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["changed_bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": 2,
                "spacing1": native_scalar(pitch),
                "dir1": [1 if join else -1, 0, 0],
                "count2": 1 if join else 2,
                "spacing2": native_scalar(width),
                "dir2": [0, -1, 0],
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []
        verify(backend, initial, 25)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial, 25)
        for name, value, size, w in (
            (length_name, initial + 6, initial + 6, 25),
            ("width_mm", 29, initial + 6, 29),
            (length_name, initial - 4, initial - 4, 29),
            ("width_mm", 25, initial - 4, 25),
            (length_name, initial, initial, 25),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(backend, size, w)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, size, w)

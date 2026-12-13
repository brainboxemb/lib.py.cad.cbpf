"""Research the actual round-mark and overlapping spherical relief geometry."""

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


def test_symbolic_relief_after_round_marks(native_case, native_session, native_query):
    """Given: Four through round marks on the actual BusPrint template edges.
    When: Apply and repeat the spherical relief at the existing mark centers.
    Then: The overlap removes only additional material and follows saved edits.
    """
    output, command = native_case("symbolic_round_mark_relief_overlap")
    design = output / "model.sc"
    pcb = ParameterIR("pcb_length_mm", LiteralIR(64), "mm")
    width = ParameterIR("pcb_width_mm", LiteralIR(25), "mm")
    length = add_scalar(pcb, 18)
    x = add_scalar(scale_scalar(length, 0.5), -6)
    y = scale_scalar(width, 0.5)
    pitch = add_scalar(length, -12)
    stock = ShapeIR(BoxIR(length, width, 2), anchor=Anchor.BOTTOM, name="Plate")
    mark = CylinderTranslator().translate(CylinderIR(1.5, 4), (x, y, 1), "cut", "Plate")
    relief = SphereTranslator().translate(SphereIR(1), (x, y, -0.1), "cut", "Plate")

    # Independent integral of the extra half-disc outside the through mark.
    r = 0.75
    cap = math.sqrt(1 - r**2)
    extra = math.pi / 2 * (
        (1 - r**2) * (cap - 0.1) - (cap**3 - 0.1**3) / 3
    )
    per_mark = math.pi * r**2 + extra

    def verify(backend, pcb_length, w, *, relieved):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        size = pcb_length + 18
        removed = per_mark if relieved else math.pi * r**2
        assert body.volume_mm3 == pytest.approx(size * w * 2 - 4 * removed, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-size / 2, -w / 2, 0), abs=1e-5)
        assert body.maximum == pytest.approx((size / 2, w / 2, 2), abs=1e-5)
        points = [
            (sx * (size / 2 - 6), sy * (w / 2 - offset))
            for sx in (-1, 1)
            for sy in (-1, 1)
            for offset in (0.85, 1.2)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Plate"], "clouds": False,
                "rays": [
                    {"origin": [px, py, -5], "dir": [0, 0, 1]}
                    for px, py in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        depth = math.sqrt(1 - 0.85**2) - 0.1 if relieved else 0
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [depth, 0] * 4, abs=1e-5
        )

    def apply_and_repeat(backend, seed):
        request = seed.to_dict()
        observed = native_query(backend, request["command"], request["params"])
        assert observed["bodies"] == ["Plate"]
        assert observed["created_bodies"] == observed["removed_bodies"] == []
        identity = observed["feature"]
        assert type(identity) is int and identity >= 0
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        assert isinstance(name, str) and name
        repeated = native_query(
            backend, "solid.pattern.rectangular",
            {
                "features": [name],
                "count1": 2, "spacing1": native_scalar(pitch),
                "dir1": [1, 0, 0], "alignment": "right", "reversed": True,
                "count2": 2, "spacing2": native_scalar(width),
                "dir2": [0, 1, 0], "alignment2": "right", "reversed2": True,
            },
        )
        assert repeated["bodies"] == ["Plate"]
        assert repeated["created_bodies"] == repeated["removed_bodies"] == []

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((stock,)))
        apply_and_repeat(backend, mark)
        verify(backend, 64, 25, relieved=False)
        apply_and_repeat(backend, relief)
        verify(backend, 64, 25, relieved=True)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 64, 25, relieved=True)
        for name, value, size, w in (
            ("pcb_length_mm", 68, 68, 25),
            ("pcb_width_mm", 29, 68, 29),
            ("pcb_length_mm", 60, 60, 29),
            ("pcb_width_mm", 25, 60, 25),
            ("pcb_length_mm", 64, 64, 25),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(backend, size, w, relieved=True)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, size, w, relieved=True)

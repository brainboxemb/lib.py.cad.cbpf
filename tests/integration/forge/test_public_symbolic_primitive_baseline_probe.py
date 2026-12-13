"""Research actual public moved primitive feature behavior before extension."""

import math

import pytest

from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.shape import BodyMoveIR, BodyPatternIR, BooleanIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError


def test_public_moved_cylinder_current_refusal(native_case, forge_session):
    """Given: A symbolic cylinder moved onto the BusPrint mounting plate.
    When: Select that applied join using the existing public rectangular pattern.
    Then: Record the current refusal rather than assume the command probe is API support.
    """
    output, command = native_case("public_moved_cylinder_current_refusal")
    source = """
from cbpf import Anchor, Box, Cylinder

pcb_length_mm = 64
height_mm = 2
plate = Box(pcb_length_mm + 18, 25, 2, anchor=Anchor.BOTTOM, name="Plate")
post = Cylinder(d=8, h=height_mm, anchor=Anchor.BOTTOM).move(
    x=-pcb_length_mm / 2 + 4, y=-0.5, z=2,
)
plate = plate + post
model = plate.rectangular_pattern(post, count=(2, 1), spacing=(pcb_length_mm-8, 12))
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="moved_cylinder.py")
        (root,) = model.objects
        assert isinstance(root, ShapeIR)
        pattern = root.geometry
        assert isinstance(pattern, BodyPatternIR)
        assert pattern.operation_ref == 0
        applied = pattern.source.geometry
        assert isinstance(applied, BooleanIR)
        assert isinstance(applied.right.geometry, BodyMoveIR)
        with pytest.raises(ForgeError) as caught:
            ShapeTranslator().translate(model)
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
        assert caught.value.phase == "backend_translation"


def test_public_moved_sphere_current_geometry(native_case, forge_session, native_query):
    """Given: A symbolically moved sphere cut and its public rectangular repeat.
    When: Execute the current actual consuming Combine plan and edit the saved model.
    Then: Independently measure whether the present route retains correct relief stations.
    """
    output, command = native_case("public_moved_sphere_current_geometry")
    design = output / "model.sc"
    source = """
from cbpf import Anchor, Box, Sphere

length_mm = 82
width_mm = 25
plate = Box(length_mm, width_mm, 2, anchor=Anchor.BOTTOM, name="Plate")
relief = Sphere(d=2).move(x=length_mm/2-6, y=width_mm/2, z=-0.1)
plate = plate - relief
model = plate.rectangular_pattern(
    relief, count=(2, 2), spacing=(length_mm-12, width_mm), reversed=(True,True)
)
"""

    def verify(backend, length, width):
        (body,) = backend.measure()
        assert body.name == "Plate" and body.closed
        expected = 2 * length * width - 4 * math.pi * 0.9**2 * (1 - 0.9 / 3) / 2
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-length/2, -width/2, 0), abs=1e-5)
        assert body.maximum == pytest.approx((length/2, width/2, 2), abs=1e-5)
        points = [
            (sx * (length/2 - 6) + offset, sy * (width/2 - 0.2))
            for sx in (-1, 1) for sy in (-1, 1) for offset in (0, 1.2)
        ]
        hits = native_query(
            backend, "view.pick",
            {"bodies": ["Plate"], "clouds": False,
             "rays": [
                 {"origin": [x, y, -5], "dir": [0, 0, 1]} for x, y in points
             ]},
        )["hits"]
        assert len(hits) == len(points)
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [-0.1 + math.sqrt(1 - 0.2**2), 0] * 4, abs=1e-5
        )

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="moved_sphere.py")
        (root,) = model.objects
        assert isinstance(root, ShapeIR)
        pattern = root.geometry
        assert isinstance(pattern, BodyPatternIR)
        assert pattern.source_step == 0
        applied = pattern.source.geometry
        assert isinstance(applied, BooleanIR)
        assert isinstance(applied.right.geometry, BodyMoveIR)
        plan = ShapeTranslator().translate(model)
        (combine_index,) = [
            i for i, step in enumerate(plan) if isinstance(step.command, CombineCommand)
        ]
        assert plan[combine_index].tool is not None
        assert plan[-1].command.feature_sources == (combine_index,)
        forge.execute(model)
        verify(backend, 82, 25)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 82, 25)
        for name, value, length, width in (
            ("length_mm", 86, 86, 25),
            ("width_mm", 29, 86, 29),
            ("length_mm", 78, 78, 29),
            ("width_mm", 25, 78, 25),
            ("length_mm", 82, 82, 25),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(backend, length, width)
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, length, width)

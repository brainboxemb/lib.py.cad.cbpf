"""Public render detail selection uses ordinary enum and component semantics."""

import pytest

from forge import RenderDetail
from forge.forge import Forge
from forge.ir.component import ComponentIR, OccurrenceIR


_SOURCE = """
from forge import Box, RenderDetail, component

@component
class PurchasedPart:
    render_detail = RenderDetail.BASIC
    width_mm = 20

    def build(self):
        Box(self.width_mm, 10, 5)
        if self.render_detail == RenderDetail.DETAILED:
            Box(2, 2, 1).move(x=5, z=3)
"""


def test_public_render_detail_values():
    """Given the public enum, assert its exact initial members and values."""
    assert [(member.name, member.value) for member in RenderDetail] == [
        ("BASIC", "basic"),
        ("DETAILED", "detailed"),
    ]


@pytest.mark.parametrize(("level", "body_count"), [("BASIC", 1), ("DETAILED", 2)])
def test_render_detail_selects_geometry_not_native_parameter(level, body_count):
    """Given a purchased part, select a level and verify its authored geometry."""
    model = Forge().load_model(
        _SOURCE + f"\nmodel = PurchasedPart(render_detail=RenderDetail.{level})\n"
    )
    (part,) = model.objects
    assert isinstance(part, ComponentIR)
    assert part.name == "PurchasedPart"
    assert len(part.objects) == body_count
    assert {p.name: p.evaluate() for p in model.parameters} == {"width_mm": 20}
    assert part.objects[0].geometry.length.evaluate() == 20


def test_linked_copy_keeps_selected_detail_definition():
    """Given a detailed part, copy it and verify shared multi-body identity."""
    model = Forge().load_model(
        _SOURCE
        + """
@component
class Frame:
    def build(self):
        part = PurchasedPart(render_detail=RenderDetail.DETAILED)
        part.copy(name="Linked")

model = Frame()
"""
    )
    (frame,) = model.objects
    part, linked = frame.objects
    assert isinstance(part, ComponentIR)
    assert isinstance(linked, OccurrenceIR)
    assert linked.source is part
    assert len(part.objects) == 2
    assert not model.parameters

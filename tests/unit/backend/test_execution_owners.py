"""Run extracted executors directly with independently authored wire fixtures."""

import json
from pathlib import Path

import pytest

from cbpf.backend.solidcraft.executors.assembly import AssemblyExecutor
from cbpf.backend.solidcraft.executors.context import ExecutionContext
from cbpf.backend.solidcraft.executors.parameters import ParameterExecutor
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.executors.solid import SolidExecutor
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.backend.solidcraft.stub_connector import StubConnector
from cbpf.backend.solidcraft.translators import ShapeTranslator, SketchTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane
from cbpf.shared.logging import get_logger

EXAMPLES = Path(__file__).resolve().parents[3] / "examples"


def test_sketch_executor_without_backend():
    """Given: A typed planar rectangle and two circular sketch entities.
    When: Execute through the independent scripted sketch session.
    Then: Return exact observed boundaries, finish identity and command evidence.
    """
    exchanges = _fixture("sketch_plate")
    context = _context(exchanges)
    executor = SketchExecutor(context, SketchTranslator())
    sketch = SketchIR(
        "Plate",
        Plane.XY,
        (
            Rectangle2DIR(60, 40),
            Circle2DIR(8, (-20, 0)),
            Circle2DIR(8, (20, 0)),
        ),
    )
    try:
        assert executor.create(sketch) == (
            71,
            (("c7", "c9", "c11", "c13"), ("c15",), ("c17",)),
            1.0,
            (),
        )
    finally:
        context.session.close()
    _assert_commands(context, exchanges)


def test_solid_executor_without_backend():
    """Given: A centered neutral box and a scripted native body result.
    When: Execute directly without constructing a coordinating backend.
    Then: Return the observed body identity and exact typed command evidence.
    """
    exchanges = _fixture()
    context = _context(exchanges)
    executor = SolidExecutor(
        context, ShapeTranslator(), SketchExecutor(context, SketchTranslator())
    )
    try:
        result = executor.execute(ModelIR((ShapeIR(BoxIR(60, 40, 10)),)))
    finally:
        context.session.close()
    assert result == (("FixtureBody",), (), ())
    _assert_commands(context, exchanges)


def test_assembly_executor_without_backend():
    """Given: One component with two bodies and an independent root body.
    When: Execute the authored hierarchy through the extracted executors.
    Then: Retain exact occurrence bindings, ordered bodies and command evidence.
    """
    exchanges = _fixture("component_context")
    context = _context(exchanges)
    translator = ShapeTranslator()
    solid = SolidExecutor(
        context, translator, SketchExecutor(context, SketchTranslator())
    )
    executor = AssemblyExecutor(context, translator, solid, simulated=True)
    bracket = ComponentIR(
        "Bracket",
        (
            ShapeIR(BoxIR(60, 40, 10)),
            ShapeIR(CylinderIR(10, 20), position=(45, 0, 0)),
        ),
    )
    model = ModelIR(
        (bracket, ShapeIR(BoxIR(10, 10, 10), position=(-50, 0, 0)))
    )
    try:
        result = executor.execute(model, "direct-assembly")
    finally:
        context.session.close()
    assert result.created_bodies == ("LocalBox", "LocalCylinder", "RootBox")
    assert result.simulated
    assert executor.instances == {id(bracket): (17, 31)}
    assert context.completed_body_names == set(result.created_bodies)
    _assert_commands(context, exchanges)


@pytest.mark.parametrize("fails", [False, True])
def test_parameter_executor_without_backend(fails):
    """Given: One native parameter declaration and a scripted parameter edit.
    When: Apply a successful or failing rebuild through the parameter executor.
    Then: Preserve attempted commands and mark only failed rebuilds invalid.
    """
    exchanges = _fixture("parameter_box")[:3]
    exchanges.append(
        {
            "request": {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "execute",
                    "arguments": {
                        "command": "parameters.change",
                        "params": {"changes": {"width_mm": "80 mm"}},
                    },
                },
            },
            "response": {
                "jsonrpc": "2.0",
                "id": 3,
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": json.dumps(
                                {
                                    "errors": ["rebuild failed"] if fails else [],
                                    "changed": {"width_mm": 80},
                                }
                            ),
                        }
                    ]
                },
            },
        }
    )
    width = ParameterIR("width_mm", LiteralIR(60), "mm")
    model = ModelIR(
        (ShapeIR(BoxIR(width, 40, 10)),),
        parameter_edits=(ParameterEditIR((("width_mm", LiteralIR(80)),)),),
    )
    context = _context(exchanges)
    executor = ParameterExecutor(context)
    try:
        executor.declare(model)
        if fails:
            with pytest.raises(ForgeError, match="Native parameter edit failed"):
                executor.apply_edits(model)
        else:
            executor.apply_edits(model)
    finally:
        context.session.close()
    assert context.parameter_edit_failed is fails
    _assert_commands(context, exchanges)


def _fixture(case=""):
    return json.loads((EXAMPLES / case / "connector-fixture.json").read_text())


def _context(exchanges):
    logger = get_logger(__name__)
    session = SolidCraftSession(StubConnector(exchanges), logger)
    session.open()
    return ExecutionContext(session, logger)


def _assert_commands(context, exchanges):
    assert [command.to_dict() for command in context.commands] == [
        item["request"]["params"]["arguments"] for item in exchanges[2:]
    ]

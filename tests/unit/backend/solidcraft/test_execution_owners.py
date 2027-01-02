"""Run extracted executors directly with independently authored wire fixtures."""

import json
from pathlib import Path

import pytest

from cbpf.backend.core.stub_connector import StubConnector
from cbpf.backend.solidcraft.commands.box import BoxCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.executors.assembly import AssemblyExecutor
from cbpf.backend.solidcraft.executors.context import ExecutionContext
from cbpf.backend.solidcraft.executors.parameters import ParameterExecutor
from cbpf.backend.solidcraft.executors.sheet_metal import SheetMetalExecutor
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.executors.solid import SolidExecutor
from cbpf.backend.solidcraft.executors.topology import TopologyExecutor
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.backend.solidcraft.translators import ShapeTranslator, SketchTranslator
from cbpf.backend.solidcraft.translators.plan import PlannedCommand
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, OccurrencePatternIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, EdgeModifierIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Plane
from cbpf.shared.logging import get_logger

EXAMPLES = Path(__file__).resolve().parents[4] / "examples"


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
        result = executor.execute(ModelIR((Shape3DIR(BoxIR(60, 40, 10)),)))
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
            Shape3DIR(BoxIR(60, 40, 10)),
            Shape3DIR(CylinderIR(10, 20), position=(45, 0, 0)),
        ),
    )
    model = ModelIR((bracket, Shape3DIR(BoxIR(10, 10, 10), position=(-50, 0, 0))))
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
        (Shape3DIR(BoxIR(width, 40, 10)),),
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


def test_sheet_executor_binds_rule_and_sketch():
    """Given: A closed blank and independently scripted rule and sketch results.
    When: Bind a sheet base without constructing a coordinating backend.
    Then: Preserve the explicit rule and actual finished sketch identity.
    """
    fixture = _fixture("sketch_plate")
    exchanges = fixture[:2] + [
        _exchange(2, "sheet.rules", {}, {"rules": []}),
        _exchange(
            3,
            "sheet.manage_rules",
            {
                "name": "Rule",
                "thickness": 2,
                "bend_radius": 2,
                "k_factor": 0.5,
                "active": True,
            },
            {
                "rule": {"name": "Rule"},
                "values": {"thickness": 2, "bend_radius": 2, "k_factor": 0.5},
                "errors": [],
            },
        ),
        fixture[2],
        fixture[3],
        _exchange(6, "sketch.finish", {}, {"sketch": 71, "profiles": 1}),
    ]
    for identity, exchange in enumerate(exchanges[2:], start=2):
        exchange["request"]["id"] = identity
        exchange["response"]["id"] = identity
    context = _context(exchanges)
    executor = SheetMetalExecutor(context, SketchExecutor(context, SketchTranslator()))
    blank = SketchIR("Plate", Plane.XY, (Rectangle2DIR(60, 40),))
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)), name="Sheet")
    (step,) = ShapeTranslator().translate(ModelIR((sheet,)))
    assert step.sheet is not None
    try:
        command, identity = executor.bind_base(step.sheet, step.command, None)
    finally:
        context.session.close()
    assert identity == 71
    assert command.to_dict() == {
        "command": "sheet.flange",
        "params": {"type": "base", "sketch": 71, "rule": "Rule", "body_name": "Sheet"},
    }
    assert [command.to_dict() for command in context.commands] == [
        item["request"]["params"]["arguments"] for item in exchanges[3:]
    ]


def test_topology_executor_stages_and_resets_generated_faces():
    """Given: An operation demanded by a subsequent edge selector.
    When: Observe the native before and after faces and commit that evidence.
    Then: Bind only the generated boundary and discard evidence in a new scope.
    """
    before = [{"name": "F1:top", "exact": True}]
    after = before + [{"name": "F7:side", "exact": True}]
    exchanges = _fixture()[:2] + [
        _exchange(2, "model.faces", {"body": "Body"}, {"faces": before}),
        _exchange(3, "model.faces", {"body": "Body"}, {"faces": after}),
        _exchange(
            4,
            "model.edges",
            {"body": "Body"},
            {"edges": [{"index": 5, "name": "F1:top|F7:side"}]},
        ),
        _exchange(5, "model.faces", {"body": "Body"}, {"faces": after}),
    ]
    context = _context(exchanges)
    executor = TopologyExecutor(context)
    source = PlannedCommand(BoxCommand(10, 10, 10, (0, 0, 0), "Body"))
    modifier = EdgeModifierCommand(1, Edges.from_operation("cut"), body="Body")
    consumer = PlannedCommand(
        modifier,
        target=0,
        named_groups=((),),
        operation_sources=(0,),
        face_pairs=(None,),
    )
    try:
        executor.begin([source, consumer])
        assert executor.before_operation(1, "Body") is None
        observed = executor.before_operation(0, "Body")
        assert observed == before
        observation = executor.observe_transition(
            0, source, "Body", {"feature": 7}, None, observed
        )
        assert observation.generated == frozenset({"F7:side"})
        executor.commit(0, observation)
        bound, faces = executor.bind_edges(consumer, modifier, "Body")
        assert bound.references == (5,)
        assert faces["faces"] == after
        executor.begin([source])
        assert executor.before_operation(0, "Body") is None
    finally:
        context.session.close()
    assert context.commands == ()


def test_solid_reuses_only_current_edge_binding_faces():
    """Given: Two consecutive chamfers, the second using the first's lineage.
    When: Execute neutral IR with strict pre/post-mutation native exchanges.
    Then: The first pre-state is queried once and the second binds fresh edges.
    """
    base = Shape3DIR(BoxIR(10, 10, 10), name="Body")
    first = Shape3DIR(
        EdgeModifierIR(base, 1, Edges.ALL, kind="chamfer"),
        name="Body",
        operation_name="outer",
    )
    second = Shape3DIR(
        EdgeModifierIR(first, 0.5, Edges.from_operation("outer"), kind="chamfer"),
        name="Body",
    )
    original = [
        {"name": "F1:top", "exact": True},
        {"name": "F1:side", "exact": True},
    ]
    changed = original + [{"name": "F7:bevel", "exact": True}]
    exchanges = _fixture()[:2] + [
        _exchange(
            2,
            "solid.box",
            {
                "length": 10,
                "width": 10,
                "height": 10,
                "corner": [-5, -5, -5],
                "operation": "new",
                "body_name": "Body",
            },
            {
                "created_bodies": ["Body"],
                "changed_bodies": [],
                "removed_bodies": [],
                "bodies": ["Body"],
            },
        ),
        _exchange(
            3,
            "model.edges",
            {"body": "Body"},
            {"edges": [{"index": 3, "name": "F1:top|F1:side"}]},
        ),
        _exchange(
            4, "model.faces", {"body": "Body"}, {"body": "Body", "faces": original}
        ),
        _exchange(
            5,
            "solid.chamfer",
            {
                "body": "Body",
                "edges": [{"body": "Body", "index": 3}],
                "tangent_chain": False,
                "name": "outer",
                "distance": 1,
            },
            {
                "feature": 7,
                "created_bodies": [],
                "changed_bodies": ["Body"],
                "removed_bodies": [],
                "bodies": ["Body"],
            },
        ),
        _exchange(
            6, "model.faces", {"body": "Body"}, {"body": "Body", "faces": changed}
        ),
        _exchange(
            7,
            "model.edges",
            {"body": "Body"},
            {"edges": [{"index": 19, "name": "F1:top|F7:bevel"}]},
        ),
        _exchange(
            8, "model.faces", {"body": "Body"}, {"body": "Body", "faces": changed}
        ),
        _exchange(
            9,
            "solid.chamfer",
            {
                "body": "Body",
                "edges": [{"body": "Body", "index": 19}],
                "tangent_chain": False,
                "distance": 0.5,
            },
            {
                "feature": 8,
                "created_bodies": [],
                "changed_bodies": ["Body"],
                "removed_bodies": [],
                "bodies": ["Body"],
            },
        ),
    ]
    context = _context(exchanges)
    executor = SolidExecutor(
        context, ShapeTranslator(), SketchExecutor(context, SketchTranslator())
    )
    try:
        assert executor.execute(ModelIR((second,))) == (("Body",), (), (7, 8))
    finally:
        context.session.close()


def test_reused_prior_faces_reject_foreign_receiver():
    """Given: A demanded modifier and a face response from a different body.
    When: Attempt to reuse the response as the pre-mutation observation.
    Then: Reject the foreign identity without any additional native request.
    """
    context = _context(_fixture()[:2])
    executor = TopologyExecutor(context)
    source = PlannedCommand(
        EdgeModifierCommand(1, Edges.ALL, body="Body", name="outer")
    )
    consumer = PlannedCommand(
        EdgeModifierCommand(1, Edges.from_operation("outer"), body="Body"),
        target=0,
        named_groups=((),),
        operation_sources=(0,),
        face_pairs=(None,),
    )
    try:
        executor.begin([source, consumer])
        with pytest.raises(ForgeError, match="exact receiver"):
            executor.before_operation(0, "Body", {"body": "Other", "faces": []})
    finally:
        context.session.close()


def test_component_rename_reserves_free_physical_name():
    """Allocate a free physical name for a component body.

    Given: Two occupied names differing by case and a current body named Stock.
    When: Request Corner or retain Stock through the solid executor.
    Then: Corner receives suffix (3) and Stock retains its name.
    """
    logger = get_logger(__name__)
    context = ExecutionContext(SolidCraftSession(StubConnector([]), logger), logger)
    executor = SolidExecutor(
        context, ShapeTranslator(), SketchExecutor(context, SketchTranslator())
    )
    context.completed_body_names.update({"Corner", "corner (2)"})
    assert executor._available_body_name("Corner", "Stock", {"Stock"}) == "Corner (3)"
    assert executor._available_body_name("Stock", "Stock", {"Stock"}) == "Stock"


def test_component_fallback_checks_exact_native_owner():
    """Validate body membership against the observed component list.

    Given: A scripted component list containing Corner and Body8 in distinct components.
    When: Verify the expected body owner through the solid executor.
    Then: Correct ownership passes; foreign and missing body identities are rejected.
    """

    class Session:
        def call(self, name, arguments):
            assert name == "execute"
            assert arguments == {"command": "component.list", "params": {}}
            return {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(
                            {
                                "components": [
                                    {"id": 1, "bodies": ["Corner"]},
                                    {"id": 2, "bodies": ["Body8"]},
                                ],
                            }
                        ),
                    }
                ]
            }

    context = ExecutionContext(Session(), get_logger(__name__))
    executor = SolidExecutor(
        context, ShapeTranslator(), SketchExecutor(context, SketchTranslator())
    )
    executor._verify_native_body_owner(2, "Body8")
    for owner, body in [(1, "Body8"), (2, "Corner"), (2, "Missing")]:
        with pytest.raises(ForgeError, match="does not belong"):
            executor._verify_native_body_owner(owner, body)


def _exchange(identity, command, params, response):
    return {
        "request": {
            "jsonrpc": "2.0",
            "id": identity,
            "method": "tools/call",
            "params": {
                "name": "execute",
                "arguments": {"command": command, "params": params},
            },
        },
        "response": {
            "jsonrpc": "2.0",
            "id": identity,
            "result": {"content": [{"type": "text", "text": json.dumps(response)}]},
        },
    }


def _fixture(case=""):
    return json.loads((EXAMPLES / case / "connector-fixture.json").read_text())


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-SCOPE", id="TEST-SHAPE-PATTERN-TOOL-PREFLIGHT"
)
@pytest.mark.parametrize("shared", [False, True])
def test_assembly_preflight_ordinary_pattern_tool(shared):
    """Given: A linked definition or independently shared seed across owners.
    When: Validate all assembly plans before creating any component.
    Then: Permit a linked occurrence but reject independent seed use.
    """
    context = _context(_fixture()[:2])
    translator = ShapeTranslator()
    solid = SolidExecutor(
        context, translator, SketchExecutor(context, SketchTranslator())
    )
    executor = AssemblyExecutor(context, translator, solid, simulated=True)
    seed = Shape3DIR(CylinderIR(4, 8), position=(-20, -5, 4))
    pattern = Shape3DIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (3, 2),
            (10, 12),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    plate = Shape3DIR(BoxIR(60, 40, 5))
    joined = Shape3DIR(BooleanIR(plate, pattern, "join"))
    definition = ComponentIR("First", (joined,))
    second = ComponentIR("Second", (seed,)) if shared else OccurrenceIR(definition)
    model = ModelIR((definition, second))
    try:
        if shared:
            with pytest.raises(ForgeError, match="exclusive authored use"):
                executor.validate_plans(model)
        else:
            executor.validate_plans(model)
        assert not context.commands
    finally:
        context.session.close()


@pytest.mark.parametrize("kind", ["linked", "nested", "multiple"])
def test_occurrence_pattern_preflight_rejects_unmanaged_sources(kind):
    """Given: A linked, nested or multiple neutral pattern intent.
    When: Execute the assembly plan.
    Then: Reject the unsupported producer before any CAD command.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
    other = ComponentIR("Other", (Shape3DIR(BoxIR(3, 5, 2)),))
    linked = OccurrenceIR(part)
    row = OccurrencePatternIR(part, 3, 15, (1, 0, 0))
    if kind == "linked":
        objects = (part, linked, OccurrencePatternIR(linked, 3, 15, (1, 0, 0)))
    elif kind == "nested":
        objects = (ComponentIR("Group", (part, row), assembly=True),)
    else:
        objects = (
            part,
            other,
            row,
            OccurrencePatternIR(other, 2, 20, (0, 1, 0)),
        )
    model = ModelIR(objects)
    context = _context(_fixture()[:2])
    translator = ShapeTranslator()
    solid = SolidExecutor(
        context, translator, SketchExecutor(context, SketchTranslator())
    )
    executor = AssemblyExecutor(context, translator, solid, simulated=True)
    try:
        with pytest.raises(ForgeError) as caught:
            executor.execute(model, "unsupported-pattern")
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
        assert caught.value.phase == "backend_translation"
        assert not context.commands
        assert not executor.instances
    finally:
        context.session.close()


def _context(exchanges):
    logger = get_logger(__name__)
    session = SolidCraftSession(StubConnector(exchanges), logger)
    session.open()
    return ExecutionContext(session, logger)


def _assert_commands(context, exchanges):
    assert [command.to_dict() for command in context.commands] == [
        item["request"]["params"]["arguments"] for item in exchanges[2:]
    ]

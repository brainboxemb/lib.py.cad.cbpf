import json
from pathlib import Path

import pytest

from cbpf import Box, Component, Cylinder, ForgeError, Plane, Rectangle2D, Sphere
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.backend.solidcraft.executors.context import ExecutionContext
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.executors.solid import SolidExecutor
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.backend.solidcraft.translators import SketchTranslator
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.forge import Forge
from cbpf.frontend.authoring import collect_roots
from cbpf.ir import BodyCopyIR, BodyRenameIR, ModelIR
from cbpf.shared.logging import get_logger


def test_authored_names_without_backend():
    assert Box(10, 20, 30).name is None
    assert Cylinder(d=5, h=10, name="Pin").name == "Pin"
    assert Sphere(5, name="Ball").name == "Ball"
    assert Rectangle2D(10, 20).extrude(5, name="Plate").name == "Plate"


def test_name_propagation():
    source = Box(10, 20, 30, name="Plate")
    result = source - Cylinder(d=4, h=40, name="Tool")
    assert result.name == "Plate"
    assert result.move(x=1).mirror(Plane.YZ).name == "Plate"


def test_copy_and_rename_root_semantics():
    with collect_roots() as roots:
        source = Box(10, 20, 30, name="Left")
        copy = source.copy(name="Right")
        assert tuple(roots.values()) == (source, copy)
        assert isinstance(copy.to_ir().geometry, BodyCopyIR)
        assert copy.to_ir().geometry.source is source.to_ir()
        renamed = copy.rename("Other")
        assert tuple(roots.values()) == (source, renamed)
        assert isinstance(renamed.to_ir().geometry, BodyRenameIR)
        assert copy.name == "Right"
        assert renamed.name == "Other"
        assert source.name == "Left"


@pytest.mark.parametrize("name", ["", " ", "a" * 129, 3])
def test_invalid_body_name(name):
    with pytest.raises(ForgeError, match="body name"):
        Box(10, 20, 30, name=name)


def test_stale_copy_source_rejected():
    with collect_roots():
        source = Box(10, 20, 30)
        source.move(x=10)
        with pytest.raises(ForgeError, match="current body root"):
            source.copy()


def test_copy_is_native_not_a_second_source_realization():
    source = Box(60, 40, 10) - Cylinder(d=8, h=20)
    copy = source.copy(name="Right").move(x=100)
    plan, roots = ShapeTranslator().plan_model(ModelIR((source.to_ir(), copy.to_ir())))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CylinderCommand",
        "CopyBodyCommand",
        "MoveCommand",
    ]
    assert plan[2].target == 1
    assert plan[3].target == 2
    assert roots == (1, 3)


def test_copy_precedes_later_source_cut():
    source = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20)
    copy = source.copy(name="Right")
    cut = source - Cylinder(d=4, h=20).move(x=15)
    plan, roots = ShapeTranslator().plan_model(ModelIR((cut.to_ir(), copy.to_ir())))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CylinderCommand",
        "CopyBodyCommand",
        "CylinderCommand",
    ]
    assert plan[2].target == plan[3].target == 1
    assert roots == (3, 2)


def test_equal_shapes_are_distinct_copy_sources():
    a = Box(10, 20, 30)
    b = Box(10, 20, 30)
    copy = b.copy()
    plan, roots = ShapeTranslator().plan_model(
        ModelIR((a.to_ir(), b.to_ir(), copy.to_ir()))
    )
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "BoxCommand",
        "CopyBodyCommand",
    ]
    assert plan[-1].target == 1
    assert roots == (0, 1, 2)


def test_explicit_copy_selection_removes_only_source():
    source = Box(10, 20, 30)
    copy = source.copy()
    plan, roots = ShapeTranslator().plan_model(ModelIR((copy.to_ir(),)))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CopyBodyCommand",
        "RemoveCommand",
    ]
    assert plan[1].target == plan[2].target == 0
    assert roots == (1,)


def test_duplicate_explicit_final_names_are_rejected():
    a = Box(10, 20, 30, name="Plate")
    b = a.copy(name="Plate")
    with pytest.raises(ForgeError, match="Duplicate final body name"):
        ShapeTranslator().plan_model(ModelIR((a.to_ir(), b.to_ir())))


@pytest.mark.parametrize(
    ("index", "changes"),
    [
        (4, {"created_bodies": ["Left"]}),
        (4, {"removed_bodies": ["Left"]}),
        (4, {"created_bodies": ["Other"]}),
        (5, {"name": "Other"}),
    ],
)
def test_invalid_native_copy_or_rename_response(index, changes):
    folder = Path(__file__).resolve().parents[2] / "examples/body_copy"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    content = fixture[index]["response"]["result"]["content"][0]
    content["text"] = json.dumps({**json.loads(content["text"]), **changes})
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with pytest.raises(ForgeError), forge:
        forge.execute(ir)


def test_cross_group_copy_is_not_rebuilt(tmp_path: Path):
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box, Component\n"
        "source = Box(10, 20, 30)\n"
        'with Component("Other"):\n'
        "    Box(2, 2, 2)\n"
        "copy = source.copy().move(x=50)\n"
    )
    forge = Forge()
    ir = forge.load_file_model(script)
    folder = Path(__file__).resolve().parents[2] / "examples/body_copy"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture[:2]))
    forge.configure_backend(backend)
    with forge:
        with pytest.raises(ForgeError, match="across component or placement"):
            forge.execute(ir)
        assert not backend.last_commands


def test_copy_within_component_is_one_native_source():
    with Component("Part") as part:
        source = Box(10, 20, 30)
        source.copy().move(x=50)
    plan, roots = ShapeTranslator().plan_model(ModelIR(part.to_ir().objects))
    assert [type(step.command).__name__ for step in plan] == [
        "BoxCommand",
        "CopyBodyCommand",
        "MoveCommand",
    ]
    assert roots == (0, 2)


def test_component_rename_reserves_free_physical_name():
    logger = get_logger(__name__)
    context = ExecutionContext(SolidCraftSession(StubConnector([]), logger), logger)
    executor = SolidExecutor(
        context, ShapeTranslator(), SketchExecutor(context, SketchTranslator())
    )
    context.completed_body_names.update({"Corner", "corner (2)"})
    assert executor._available_body_name("Corner", "Stock", {"Stock"}) == "Corner (3)"
    assert executor._available_body_name("Stock", "Stock", {"Stock"}) == "Stock"


def test_component_fallback_checks_exact_native_owner():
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

import ast
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "src/forge"


def test_layer_dependencies() -> None:
    allowed = {
        "__init__.py": {
            "forge.frontend",
            "forge.diagnostics",
            "forge.geometry",
            "forge.ir.shape",
        },
        "__main__.py": {
            "argparse",
            "json",
            "sys",
            "contextlib",
            "dataclasses",
            "forge.backend.solidcraft",
            "pathlib",
            "forge.forge",
            "forge.diagnostics",
        },
        "forge.py": {
            "forge.frontend.authoring",
            "re",
            "runpy",
            "traceback",
            "types",
            "pathlib",
            "forge.frontend.shapes.shape",
            "forge.frontend.sketch",
            "forge.backend",
            "forge.ir.model",
            "forge.diagnostics",
        },
        "diagnostics.py": {"pathlib"},
        "frontend/__init__.py": {"forge.frontend.shapes", "forge.frontend.sketch"},
        "frontend/authoring.py": {"collections.abc", "contextlib", "contextvars"},
        "frontend/sketch.py": {
            "forge.frontend.authoring",
            "forge.frontend.shapes.shape",
            "forge.geometry.direction",
            "forge.ir.extrude",
            "forge.ir.shape",
            "copy",
            "__future__",
            "contextvars",
            "dataclasses",
            "types",
            "typing",
            "forge.diagnostics",
            "forge.geometry.plane",
            "forge.ir.sketch",
        },
        "frontend/shapes/__init__.py": {
            "forge.frontend.shapes.box",
            "forge.frontend.shapes.cylinder",
            "forge.frontend.shapes.sphere",
            "forge.frontend.shapes.shape",
        },
        "frontend/shapes/box.py": {
            "forge.ir",
            "forge.frontend.shapes.shape",
            "forge.geometry",
        },
        "frontend/shapes/shape.py": {
            "forge.frontend.authoring",
            "__future__",
            "forge.ir.shape",
            "forge.geometry",
            "forge.diagnostics",
        },
        "frontend/shapes/cylinder.py": {
            "forge.frontend.shapes.shape",
            "forge.geometry",
            "forge.ir",
        },
        "frontend/shapes/sphere.py": {
            "forge.frontend.shapes.shape",
            "forge.ir",
            "forge.geometry",
        },
        "geometry/__init__.py": {
            "forge.geometry.direction",
            "forge.geometry.anchor",
            "forge.geometry.axis",
            "forge.geometry.plane",
            "forge.geometry.vector",
        },
        "geometry/anchor.py": {"__future__", "enum", "forge.diagnostics"},
        "geometry/axis.py": {"enum"},
        "geometry/direction.py": {"enum"},
        "ir/extrude.py": {
            "math",
            "dataclasses",
            "forge.diagnostics",
            "forge.geometry.direction",
            "forge.ir.sketch",
        },
        "backend/solidcraft/commands/extrude.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/extrude.py": {
            "math",
            "dataclasses",
            "forge.backend.solidcraft.commands.extrude",
            "forge.diagnostics",
            "forge.geometry.direction",
            "forge.geometry.plane",
            "forge.ir.extrude",
            "forge.ir.sketch",
        },
        "geometry/plane.py": {"enum"},
        "geometry/frame.py": {"__future__", "math", "dataclasses"},
        "geometry/vector.py": {"math", "dataclasses", "forge.diagnostics"},
        "ir/__init__.py": {
            "forge.ir.extrude",
            "forge.ir.box",
            "forge.ir.model",
            "forge.ir.sketch",
            "forge.ir.shape",
            "forge.ir.cylinder",
            "forge.ir.sphere",
        },
        "ir/dimensions.py": {"math", "forge.diagnostics"},
        "ir/cylinder.py": {
            "dataclasses",
            "forge.diagnostics",
            "forge.geometry",
            "forge.ir.dimensions",
        },
        "ir/sphere.py": {"dataclasses", "forge.ir.dimensions"},
        "ir/box.py": {"dataclasses", "forge.ir.dimensions"},
        "ir/model.py": {"dataclasses", "forge.ir.shape", "forge.ir.sketch"},
        "ir/sketch.py": {
            "__future__",
            "math",
            "dataclasses",
            "forge.diagnostics",
            "forge.geometry.plane",
            "forge.ir.dimensions",
        },
        "ir/shape.py": {
            "forge.ir.extrude",
            "forge.geometry",
            "forge.geometry.frame",
            "__future__",
            "math",
            "dataclasses",
            "typing",
            "forge.diagnostics",
            "forge.ir.box",
            "forge.ir.cylinder",
            "forge.ir.sphere",
        },
        "backend/__init__.py": {"abc", "dataclasses", "pathlib", "forge.ir.model"},
        "backend/solidcraft/__init__.py": {
            "forge.backend.solidcraft.backend",
            "forge.backend.solidcraft.connector",
            "forge.backend.solidcraft.stub_connector",
        },
        "backend/solidcraft/session.py": {
            "json",
            "typing",
            "forge.diagnostics",
            "forge.backend.solidcraft.connector",
        },
        "backend/solidcraft/connector.py": {
            "abc",
            "subprocess",
            "tempfile",
            "pathlib",
            "queue",
            "threading",
            "typing",
            "forge.diagnostics",
        },
        "backend/solidcraft/stub_connector.py": {
            "json",
            "copy",
            "typing",
            "forge.diagnostics",
            "forge.backend.solidcraft.connector",
        },
        "backend/solidcraft/backend.py": {
            "forge.backend.solidcraft.commands.extrude",
            "base64",
            "dataclasses",
            "json",
            "math",
            "pathlib",
            "typing",
            "uuid",
            "forge.backend",
            "forge.backend.solidcraft.commands",
            "forge.backend.solidcraft.commands.sketch",
            "forge.ir.sketch",
            "forge.backend.solidcraft.session",
            "forge.backend.solidcraft.connector",
            "forge.diagnostics",
            "forge.backend.solidcraft.translators",
            "forge.ir.model",
        },
        "backend/solidcraft/commands/__init__.py": {
            "forge.backend.solidcraft.commands.box",
            "forge.backend.solidcraft.commands.combine",
            "forge.backend.solidcraft.commands.cylinder",
            "forge.backend.solidcraft.commands.sphere",
            "forge.backend.solidcraft.commands.move",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/command.py": {"abc", "dataclasses", "__future__"},
        "backend/solidcraft/commands/sketch.py": {
            "dataclasses",
            "typing",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/box.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/combine.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/cylinder.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/move.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/sphere.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/__init__.py": {
            "forge.backend.solidcraft.translators.shape",
            "forge.backend.solidcraft.translators.sketch",
        },
        "backend/solidcraft/translators/shape.py": {
            "forge.backend.solidcraft.translators.extrude",
            "forge.ir.extrude",
            "dataclasses",
            "typing",
            "forge.backend.solidcraft.commands",
            "forge.backend.solidcraft.translators.primitives3d.box",
            "forge.backend.solidcraft.translators.primitives3d.cylinder",
            "forge.backend.solidcraft.translators.primitives3d.primitive",
            "forge.backend.solidcraft.translators.primitives3d.sphere",
            "forge.diagnostics",
            "forge.ir.model",
            "forge.ir.shape",
        },
        "backend/solidcraft/translators/sketch.py": {
            "typing",
            "forge.backend.solidcraft.commands",
            "forge.backend.solidcraft.commands.sketch",
            "forge.backend.solidcraft.translators.primitives2d.circle",
            "forge.backend.solidcraft.translators.primitives2d.primitive",
            "forge.backend.solidcraft.translators.primitives2d.rectangle",
            "forge.diagnostics",
            "forge.ir.sketch",
        },
        "backend/solidcraft/translators/primitives3d/__init__.py": set(),
        "backend/solidcraft/translators/primitives2d/__init__.py": set(),
        "backend/solidcraft/translators/primitives3d/primitive.py": {
            "abc",
            "typing",
            "forge.backend.solidcraft.commands.command",
            "forge.geometry.frame",
        },
        "backend/solidcraft/translators/primitives2d/primitive.py": {
            "abc",
            "typing",
            "forge.backend.solidcraft.commands.sketch",
        },
        **{
            f"backend/solidcraft/translators/primitives3d/{name}.py": {
                f"forge.backend.solidcraft.commands.{name}",
                "forge.backend.solidcraft.translators.primitives3d.primitive",
                "forge.geometry.frame",
                "forge.geometry",
                f"forge.ir.{name}",
            }
            for name in ("box", "cylinder", "sphere")
        },
        **{
            f"backend/solidcraft/translators/primitives2d/{name}.py": {
                "forge.backend.solidcraft.commands.sketch",
                "forge.backend.solidcraft.translators.primitives2d.primitive",
                "forge.ir.sketch",
            }
            for name in ("rectangle", "circle")
        },
    }
    assert {str(p.relative_to(SOURCE)) for p in SOURCE.rglob("*.py")} == set(allowed)
    for name, imports in allowed.items():
        tree = ast.parse((SOURCE / name).read_text(encoding="utf-8"))
        actual = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                actual.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                assert node.level == 0
                actual.add(node.module)
        assert actual <= imports


def test_public_definitions_precede_private_helpers() -> None:
    for path in SOURCE.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        scopes = [tree, *(n for n in tree.body if isinstance(n, ast.ClassDef))]
        for scope in scopes:
            private_seen = False
            for node in scope.body:
                if isinstance(node, (ast.ClassDef, ast.FunctionDef)):
                    if node.name.startswith("_") and not node.name.startswith("__"):
                        private_seen = True
                    elif not node.name.startswith("_"):
                        assert not private_seen, (path, node.name)


def test_engine_has_no_concrete_geometry_dependency() -> None:
    for name in ("forge.py", "__main__.py", "backend/solidcraft/backend.py"):
        tree = ast.parse((SOURCE / name).read_text(encoding="utf-8"))
        assert not any(
            isinstance(node, ast.Name)
            and node.id
            in {
                "Box",
                "BoxIR",
                "BoxCommand",
                "BooleanShape",
                "BooleanIR",
                "BodyMoveIR",
                "Cylinder",
                "CylinderIR",
                "Sphere",
                "SphereIR",
                "CylinderCommand",
                "SphereCommand",
            }
            for node in ast.walk(tree)
        )

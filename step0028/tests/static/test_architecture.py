import ast
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "src/forge"


def test_layer_dependencies() -> None:
    allowed = {
        "__init__.py": {
            "forge.frontend",
            "forge.frontend.component",
            "forge.shared.diagnostics",
            "forge.shared.geometry",
            "forge.ir.shape",
        },
        "__main__.py": {
            "logging",
            "argparse",
            "json",
            "sys",
            "contextlib",
            "dataclasses",
            "forge.backend.solidcraft",
            "pathlib",
            "forge.forge",
            "forge.shared.diagnostics",
        },
        "forge.py": {
            "forge.ir.component",
            "logging",
            "collections.abc",
            "contextlib",
            "forge.run_log",
            "forge.frontend.authoring",
            "forge.frontend.component",
            "re",
            "runpy",
            "traceback",
            "types",
            "pathlib",
            "forge.frontend.primitives3d.shape",
            "forge.frontend.sketch",
            "forge.frontend.primitives2d.shape",
            "forge.backend",
            "forge.ir.model",
            "forge.shared.diagnostics",
        },
        "run_log.py": {
            "json",
            "logging",
            "datetime",
            "pathlib",
            "forge.shared.diagnostics",
        },
        "shared/__init__.py": set(),
        "shared/diagnostics.py": {"pathlib"},
        "frontend/__init__.py": {
            "forge.frontend.component",
            "forge.frontend.primitives2d",
            "forge.frontend.primitives3d",
            "forge.frontend.sketch",
        },
        "frontend/authoring.py": {
            "collections.abc",
            "contextlib",
            "contextvars",
            "dataclasses",
            "forge.shared.diagnostics",
        },
        "frontend/rotation.py": {
            "forge.shared.diagnostics",
            "forge.shared.geometry",
        },
        "frontend/component.py": {
            "forge.frontend.rotation",
            "forge.shared.geometry",
            "dataclasses",
            "inspect",
            "typing",
            "forge.shared.geometry.vector",
            "__future__",
            "collections.abc",
            "functools",
            "contextlib",
            "types",
            "forge.frontend.authoring",
            "forge.frontend.primitives3d.shape",
            "forge.frontend.sketch",
            "forge.ir.component",
            "forge.shared.diagnostics",
        },
        "ir/pose.py": {
            "dataclasses",
            "forge.ir.component",
            "forge.shared.geometry.rotation",
        },
        "shared/geometry/rotation.py": {"math"},
        "shared/geometry/faces.py": {"enum"},
        "backend/solidcraft/faces.py": {
            "math",
            "dataclasses",
            "typing",
            "forge.ir.shape",
            "forge.shared.diagnostics",
            "forge.shared.geometry",
            "forge.shared.geometry.frame",
        },
        "backend/solidcraft/commands/rotate.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
            "forge.shared.geometry.rotation",
        },
        "ir/component.py": {
            "forge.ir.sketch",
            "forge.shared.geometry.vector",
            "__future__",
            "dataclasses",
            "forge.ir.shape",
            "forge.shared.diagnostics",
        },
        "backend/solidcraft/commands/naming.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/mirror.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
            "forge.shared.geometry",
        },
        "backend/solidcraft/commands/component.py": {
            "forge.ir.pose",
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "frontend/sketch.py": {
            "forge.frontend.authoring",
            "forge.frontend.primitives3d.shape",
            "forge.shared.geometry.direction",
            "forge.ir.extrude",
            "forge.ir.shape",
            "__future__",
            "contextvars",
            "dataclasses",
            "types",
            "forge.shared.diagnostics",
            "forge.shared.geometry.plane",
            "forge.ir.sketch",
        },
        "frontend/primitives2d/__init__.py": {
            "forge.frontend.primitives2d.circle",
            "forge.frontend.primitives2d.polygon",
            "forge.frontend.primitives2d.path",
            "forge.frontend.primitives2d.path_elements",
            "forge.frontend.primitives2d.rectangle",
            "forge.frontend.primitives2d.shape",
        },
        "frontend/primitives2d/shape.py": {
            "__future__",
            "copy",
            "typing",
            "forge.frontend.authoring",
            "forge.frontend.primitives3d.shape",
            "forge.frontend.sketch",
            "forge.ir.extrude",
            "forge.ir.shape",
            "forge.ir.sketch",
            "forge.shared.diagnostics",
            "forge.shared.geometry.direction",
        },
        "frontend/primitives2d/contour.py": {
            "collections.abc",
            "forge.shared.diagnostics",
            "forge.frontend.primitives2d.shape",
            "forge.ir.sketch",
        },
        "frontend/primitives2d/path.py": {
            "math",
            "collections.abc",
            "forge.frontend.primitives2d.contour",
            "forge.frontend.primitives2d.path_elements",
            "forge.ir.sketch",
            "forge.shared.diagnostics",
        },
        "frontend/primitives2d/path_elements.py": {"forge.ir.dimensions"},
        "frontend/primitives2d/polygon.py": {
            "collections.abc",
            "forge.frontend.primitives2d.contour",
            "forge.ir.sketch",
            "forge.shared.diagnostics",
        },
        "frontend/primitives2d/rectangle.py": {
            "forge.frontend.primitives2d.shape",
            "forge.ir.sketch",
        },
        "frontend/primitives2d/circle.py": {
            "forge.frontend.primitives2d.shape",
            "forge.ir.sketch",
        },
        "frontend/primitives3d/__init__.py": {
            "forge.frontend.primitives3d.box",
            "forge.frontend.primitives3d.cylinder",
            "forge.frontend.primitives3d.sphere",
            "forge.frontend.primitives3d.shape",
        },
        "frontend/primitives3d/box.py": {
            "forge.ir",
            "forge.frontend.primitives3d.shape",
            "forge.shared.geometry",
        },
        "frontend/primitives3d/shape.py": {
            "forge.frontend.rotation",
            "typing",
            "forge.frontend.authoring",
            "__future__",
            "forge.ir.shape",
            "forge.shared.geometry",
            "forge.shared.diagnostics",
        },
        "frontend/primitives3d/cylinder.py": {
            "forge.frontend.primitives3d.shape",
            "forge.shared.geometry",
            "forge.ir",
        },
        "frontend/primitives3d/sphere.py": {
            "forge.frontend.primitives3d.shape",
            "forge.ir",
            "forge.shared.geometry",
        },
        "shared/geometry/__init__.py": {
            "forge.shared.geometry.faces",
            "forge.shared.geometry.direction",
            "forge.shared.geometry.anchor",
            "forge.shared.geometry.axis",
            "forge.shared.geometry.plane",
            "forge.shared.geometry.vector",
        },
        "shared/geometry/anchor.py": {"__future__", "enum", "forge.shared.diagnostics"},
        "shared/geometry/axis.py": {"enum"},
        "shared/geometry/direction.py": {"enum"},
        "ir/extrude.py": {
            "math",
            "dataclasses",
            "forge.shared.diagnostics",
            "forge.shared.geometry.direction",
            "forge.ir.sketch",
            "forge.ir.shape",
        },
        "backend/solidcraft/commands/extrude.py": {
            "dataclasses",
            "forge.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/extrude.py": {
            "math",
            "dataclasses",
            "forge.backend.solidcraft.commands.extrude",
            "forge.shared.diagnostics",
            "forge.shared.geometry.direction",
            "forge.shared.geometry.plane",
            "forge.ir.extrude",
            "forge.ir.sketch",
        },
        "shared/geometry/plane.py": {"enum"},
        "shared/geometry/frame.py": {"__future__", "math", "dataclasses"},
        "shared/geometry/vector.py": {
            "math",
            "dataclasses",
            "forge.shared.diagnostics",
        },
        "ir/__init__.py": {
            "forge.ir.component",
            "forge.ir.extrude",
            "forge.ir.box",
            "forge.ir.model",
            "forge.ir.sketch",
            "forge.ir.shape",
            "forge.ir.cylinder",
            "forge.ir.sphere",
        },
        "ir/dimensions.py": {"math", "forge.shared.diagnostics"},
        "ir/cylinder.py": {
            "dataclasses",
            "forge.shared.diagnostics",
            "forge.shared.geometry",
            "forge.ir.dimensions",
        },
        "ir/sphere.py": {"dataclasses", "forge.ir.dimensions"},
        "ir/box.py": {"dataclasses", "forge.ir.dimensions"},
        "ir/model.py": {
            "dataclasses",
            "forge.ir.shape",
            "forge.ir.sketch",
            "forge.ir.component",
            "forge.shared.diagnostics",
        },
        "ir/sketch.py": {
            "__future__",
            "math",
            "dataclasses",
            "forge.shared.diagnostics",
            "forge.shared.geometry.plane",
            "forge.ir.dimensions",
            "typing",
            "forge.ir.shape",
        },
        "ir/shape.py": {
            "forge.ir.extrude",
            "forge.shared.geometry",
            "forge.shared.geometry.frame",
            "__future__",
            "math",
            "dataclasses",
            "typing",
            "forge.shared.diagnostics",
            "forge.ir.box",
            "forge.ir.cylinder",
            "forge.ir.sphere",
            "forge.ir.sketch",
        },
        "backend/__init__.py": {
            "forge.ir.pose",
            "abc",
            "dataclasses",
            "logging",
            "pathlib",
            "forge.ir.model",
        },
        "backend/solidcraft/__init__.py": {
            "forge.backend.solidcraft.backend",
            "forge.backend.solidcraft.connector",
            "forge.backend.solidcraft.stub_connector",
        },
        "backend/solidcraft/session.py": {
            "logging",
            "json",
            "typing",
            "forge.shared.diagnostics",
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
            "forge.shared.diagnostics",
        },
        "backend/solidcraft/stub_connector.py": {
            "json",
            "copy",
            "typing",
            "forge.shared.diagnostics",
            "forge.backend.solidcraft.connector",
        },
        "backend/solidcraft/backend.py": {
            "forge.backend.solidcraft.faces",
            "forge.backend.solidcraft.commands.mirror",
            "forge.backend.solidcraft.commands.naming",
            "forge.backend.solidcraft.commands.rotate",
            "forge.ir.pose",
            "forge.ir.component",
            "forge.ir.shape",
            "forge.backend.solidcraft.commands.component",
            "logging",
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
            "forge.shared.diagnostics",
            "forge.backend.solidcraft.translators",
            "forge.ir.model",
            "forge.shared.geometry.frame",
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
            "__future__",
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
            "forge.shared.geometry.rotation",
            "forge.backend.solidcraft.commands.mirror",
            "forge.backend.solidcraft.commands.naming",
            "forge.backend.solidcraft.commands.rotate",
            "forge.backend.solidcraft.translators.extrude",
            "forge.ir.extrude",
            "dataclasses",
            "typing",
            "forge.backend.solidcraft.commands",
            "forge.backend.solidcraft.translators.primitives3d.box",
            "forge.backend.solidcraft.translators.primitives3d.cylinder",
            "forge.backend.solidcraft.translators.primitives3d.primitive",
            "forge.backend.solidcraft.translators.primitives3d.sphere",
            "forge.shared.diagnostics",
            "forge.ir.model",
            "forge.ir.shape",
            "forge.ir.sketch",
        },
        "backend/solidcraft/translators/sketch.py": {
            "typing",
            "forge.backend.solidcraft.commands",
            "forge.backend.solidcraft.commands.sketch",
            "forge.backend.solidcraft.translators.primitives2d.circle",
            "forge.backend.solidcraft.translators.primitives2d.contour",
            "forge.backend.solidcraft.translators.primitives2d.primitive",
            "forge.backend.solidcraft.translators.primitives2d.rectangle",
            "forge.shared.diagnostics",
            "forge.ir.sketch",
            "forge.backend.solidcraft.faces",
            "forge.ir.shape",
        },
        "backend/solidcraft/translators/primitives3d/__init__.py": set(),
        "backend/solidcraft/translators/primitives2d/__init__.py": set(),
        "backend/solidcraft/translators/primitives2d/contour.py": {
            "forge.backend.solidcraft.commands.sketch",
            "forge.backend.solidcraft.translators.primitives2d.primitive",
            "forge.ir.sketch",
            "forge.shared.diagnostics",
        },
        "backend/solidcraft/translators/primitives3d/primitive.py": {
            "abc",
            "typing",
            "forge.backend.solidcraft.commands.command",
            "forge.shared.geometry.frame",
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
                "forge.shared.geometry.frame",
                "forge.shared.geometry",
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

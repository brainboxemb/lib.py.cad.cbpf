import ast
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "cadlib/src/forge"


def test_layer_dependencies() -> None:
    allowed = {
        "__init__.py": {"forge.frontend"},
        "frontend.py": {"forge.ir"},
        "ir.py": {"math", "dataclasses"},
    }
    assert {path.name for path in SOURCE.glob("*.py")} == set(allowed)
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
    for path in SOURCE.glob("*.py"):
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


def test_engine_dependency_direction() -> None:
    engine = SOURCE.parents[2] / "engine/src/forge_engine"
    assert engine.is_dir()
    for path in engine.glob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                assert not node.module.startswith("forge.frontend")

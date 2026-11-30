import ast
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "src/forge"


def test_layer_dependencies() -> None:
    allowed = {
        "__init__.py": {"forge.frontend"},
        "__main__.py": {"argparse", "json", "dataclasses", "pathlib", "forge.engine"},
        "engine.py": {"runpy", "pathlib", "forge", "forge.ir"},
        "frontend/__init__.py": {"forge.frontend.box"},
        "frontend/box.py": {"forge.ir"},
        "ir/__init__.py": {"forge.ir.box"},
        "ir/box.py": {"math", "dataclasses"},
        "backend/__init__.py": set(),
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

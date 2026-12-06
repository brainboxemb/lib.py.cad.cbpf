"""Temporary, issue-branch-only mechanical namespace migration.

Remove this helper and its workflow before requesting review. This is not
a permanent product tool. Preserve historical snapshots and semantic IDs.
"""
import ast
import re
import subprocess
from pathlib import Path


def main():
    root = Path.cwd()
    if (root / "step.txt").read_text().strip() != "step0106":
        raise RuntimeError("Unexpected migration baseline")
    if (root / "src/cbpf").exists():
        raise RuntimeError("Namespace already exists")
    subprocess.run(["git", "mv", "src/forge", "src/cbpf"], check=True)
    files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    count = 0
    for name in files:
        if not name:
            continue
        path = Path(name)
        if not path.is_file() or path.suffix not in {".py", ".yml", ".yaml", ".md", ".toml", ".json"}:
            continue
        active = (
            name.startswith(("src/cbpf/", "tests/", "examples/", "api/"))
            or name in {"api-bindings.yml", "api-concepts.yml", "model-authoring.md",
                        "AGENTS.md", "README.md", "pyproject.toml"}
            or name.startswith("docs/dhf/architecture/")
        )
        if not active:
            continue
        before = path.read_text(encoding="utf-8")
        after = rewrite(before, python=path.suffix == ".py")
        if name == "pyproject.toml":
            after = after.replace('known-first-party = ["forge",', 'known-first-party = ["cbpf",')
        if name == "README.md":
            after = after.replace("**Migration in progress (#526):** the distribution name is `cbpf`; the active import and CLI still use `forge` until the namespace migration is completed and qualified. This is not a stable release.",
                "**Migration in progress (#526):** this branch adopts the `cbpf` distribution, import and CLI. Stable release qualification is separate.")
            after = after.replace("the import is `forge`.", "use `cbpf` for current releases and the original `forge` import for pre-migration snapshots.")
        if name == "AGENTS.md":
            after = after.replace("Forge DEV is an independent Python CAD library experiment, not production\nForge.", "CBPF is an independent kernel-less Python CAD library, not production\nForge (scpf).")
        if before != after:
            path.write_text(after, encoding="utf-8")
            count += 1
        if path.suffix == ".py":
            ast.parse(after, filename=name)
    # Namespace references in active product tooling. Historical readers
    # are adapted separately below rather than rewriting the old contracts.
    adapt_tools(root)
    (root / "step.txt").write_text("step0107\n")
    for name in ("build.yml", "ci.yml"):
        path = root / name
        content = path.read_text().replace("step0106", "step0107")
        if name == "build.yml":
            content = re.sub(r"(?m)^branch: .*", "branch: issue/526-cbpf-identity", content)
        path.write_text(content)
    design = root / "design-log.md"
    design.write_text("# Step0107 — CBPF identity migration\n\n"
        "Change 0223 / #526. S106 is the accepted baseline. No new modeling "
        "behavior; public distribution, import and CLI become cbpf. Production "
        "scpf remains unchanged. Preserve historical forge snapshots and "
        "logical contract/test IDs. Drawing follows this migration. "
        "Qualification and consumer integration remain pending.\n\n"
        "## Prior step design context\n\n" + design.read_text())
    print(f"Rewrote {count} active files; source tree moved to src/cbpf")


def rewrite(text, *, python=False):
    # Imports and qualified public symbols in source, code snippets and contracts.
    # Preserve the local name for a plain module import in Python; scope-specific
    # cleanup follows review. Never rename application variables named forge.
    text = re.sub(r"\bfrom forge(?=[.\s])", "from cbpf", text)
    if python:
        text = re.sub(r"(?m)^([ \t]*)import forge([ \t]*)(?=\n|$|#)",
                      r"\1import cbpf as forge\2", text)
    text = re.sub(r"\bimport forge(?=[.\s,;]|$)", "import cbpf", text)
    text = re.sub(r"\bpython(\d*(?:\.\d+)?) -m forge(?=\s|$|[\"'\x60])",
                  r"python\1 -m cbpf", text)
    text = text.replace("src/forge", "src/cbpf")
    text = text.replace("lib.py.cad.forge.DEV", "lib.py.cad.cbpf")
    if python:
        # Change qualified names in strings/comments, not arbitrary local
        # attribute expressions (forge.load_model, forge.backend, etc.).
        import io
        import tokenize
        tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
        lines = text.splitlines(keepends=True)
        offsets = [0]
        for line in lines:
            offsets.append(offsets[-1] + len(line))
        edits = []
        for token in tokens:
            if token.type not in {tokenize.STRING, tokenize.COMMENT}:
                continue
            value = qualified(token.string)
            if value != token.string:
                start = offsets[token.start[0] - 1] + token.start[1]
                end = offsets[token.end[0] - 1] + token.end[1]
                edits.append((start, end, value))
        for start, end, value in reversed(edits):
            text = text[:start] + value + text[end:]
    else:
        text = qualified(text)
    return text


def qualified(text):
    return re.sub(
        r"(?<![\w.])forge\.(?=[A-Z]|(?:frontend|backend|shared|ir|forge|cadmath|model_compiler|run_log|engine)(?:\.|[^a-zA-Z_]|$))",
        "cbpf.", text,
    )


def adapt_tools(root):
    def edit(relative, transform):
        path = root / "modules" / relative
        before = path.read_text()
        after = transform(before)
        ast.parse(after, filename=str(path))
        path.write_text(after)

    base = "src/forge_dev_tools/"
    edit("common/" + base + "layout.py", lambda s: s + '''

def package_name(step: Path) -> str:
    """Resolve the current package or the immutable historical namespace."""
    current = (step / "src/cbpf").is_dir()
    legacy = (step / "src/forge").is_dir()
    if current and legacy:
        raise ValueError("Mixed CBPF and historical Forge packages")
    return "cbpf" if current else "forge"
''')

    def documentation(s):
        return (s.replace("import step_name", "import package_name, step_name")
            .replace('source = step / "src"', 'source = step / "src"\n    namespace = package_name(step)')
            .replace('        "forge",\n        search_paths', '        namespace,\n        search_paths')
            .replace('f"forge.', 'f"{namespace}.')
            .replace('removeprefix("forge.")', 'removeprefix(f"{namespace}.")'))
    edit("documentation/" + base + "documentation.py", documentation)

    def modeling(s):
        s = s.replace("import step_name", "import package_name, step_name")
        s = s.replace('root = step / "api/modeling/geometry"', 'namespace = package_name(step)\n    root = step / "api/modeling/geometry"')
        s = s.replace('config = _load_yaml(step / "api-bindings.yml")', 'namespace = package_name(step)\n    config = _load_yaml(step / "api-bindings.yml")', 1)
        # generate_modeling also has a package argument.
        s = s.replace('f"forge.', 'f"{namespace}.').replace('removeprefix("forge.")', 'removeprefix(f"{namespace}.")')
        s = s.replace('startswith("forge.")', 'startswith(f"{namespace}.")').replace('{"forge.ForgeError"}', '{f"{namespace}.ForgeError"}')
        # Locate functions that need a namespace, without guessing docstring layout.
        lines = s.splitlines(keepends=True)
        tree = ast.parse(s)
        for node in reversed(tree.body):
            if isinstance(node, ast.FunctionDef):
                segment = "".join(lines[node.lineno-1:node.end_lineno])
                if "{namespace}" in segment and "namespace = package_name(step)" not in segment:
                    first = node.body[0]
                    insert = first.end_lineno if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str) else first.lineno-1
                    lines.insert(insert, "    namespace = package_name(step)\n")
        return "".join(lines)
    edit("documentation/" + base + "modeling_api.py", modeling)

    edit("documentation/" + base + "contract_example_worker.py",
        lambda s: s.replace("from importlib import import_module", "from importlib import import_module\nfrom importlib.util import find_spec")
        .replace('factory = import_module("forge.forge").Forge',
                 'namespace = "cbpf" if find_spec("cbpf") is not None else "forge"\n    factory = import_module(f"{namespace}.forge").Forge'))

    edit("verification/" + base + "developer_context.py",
        lambda s: s.replace("import documentation_root, step_name", "import documentation_root, package_name, step_name")
        .replace('        "forge",\n        search_paths=[root', '        package_name(root),\n        search_paths=[root')
        .replace('symbol.removeprefix("forge.")', 'symbol.removeprefix(f"{package_name(root)}.")'))

    edit("build/" + base + "runner.py",
        lambda s: s.replace("import documentation_root, step_name, step_path",
                            "import documentation_root, package_name, step_name, step_path")
        .replace('"--cov=forge"', 'f"--cov={package_name(step)}"'))

    for name in ("developer_evidence.py", "developer_smoke.py", "model_probe.py"):
        edit("build/" + base + name, lambda s: rewrite(s, python=True))

    # Normalize only imported module names for old and new snapshots;
    # the test ownership vocabulary and paths are unchanged.
    def test_layout(s):
        return s
    # Test-layout scope checks are deliberately left for the follow-up audit.
    # Do not silently relax the historical architecture constraints.


if __name__ == "__main__":
    main()

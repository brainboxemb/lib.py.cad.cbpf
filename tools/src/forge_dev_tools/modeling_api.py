"""Validate and render the independent public modeling contract."""

import ast
import json
import re
from pathlib import Path
from typing import Any

import yaml


def load_contract(step: Path) -> list[dict[str, Any]]:
    """Discover categorized operations, independently of implementation."""
    root = step / "api/modeling"
    operations = []
    for path in sorted(root.rglob("*.yml")):
        if path.name == "_category.yml":
            continue
        op = yaml.safe_load(path.read_text(encoding="utf-8"))
        relative = path.relative_to(root).with_suffix("")
        if op["id"] != ".".join(relative.parts):
            raise ValueError(f"Operation ID does not match path: {path}")
        _anchor(op["id"])
        categories = []
        for parent in reversed(relative.parents):
            if parent == Path("."):
                continue
            category = yaml.safe_load(
                (root / parent / "_category.yml").read_text(encoding="utf-8")
            )
            categories.append({"id": parent.as_posix(), **category})
        if not categories:
            raise ValueError(f"Uncategorized operation: {path}")
        op["categories"] = categories
        op["syntax"] = _syntax(op)
        if not op["examples"] or not op["description"] or not op["return_description"]:
            raise ValueError(f"Incomplete public contract: {path}")
        for example in op["examples"]:
            if ("code" in example) == ("file" in example):
                raise ValueError(f"Example must have exactly one code or file: {path}")
            if "file" in example:
                source = (step / example["file"]).resolve()
                if not source.is_relative_to((step / "examples").resolve()):
                    raise ValueError(f"Example file outside examples: {source}")
                example["code"] = source.read_text(encoding="utf-8")
            if not example["code"] or "expected" not in example:
                raise ValueError(f"Example lacks code or expected result: {path}")
        for param in op["parameters"]:
            if not param["description"] or not param["type"]:
                raise ValueError(f"Undocumented parameter: {path}")
        operations.append(op)
    if not operations:
        raise ValueError(f"No public modeling contract: {root}")
    return sorted(
        operations,
        key=lambda op: (
            tuple((c["order"], c["id"]) for c in op["categories"]),
            op["id"],
        ),
    )


def validate_bindings(
    step: Path, package: Any, operations: list[dict[str, Any]]
) -> dict[str, Any]:
    """Check declared operations against actual source signatures."""
    config = yaml.safe_load((step / "api-bindings.yml").read_text(encoding="utf-8"))
    bindings = config["operations"]
    if set(bindings) != {op["id"] for op in operations}:
        raise ValueError("Public operations and implementation bindings differ")
    shape_path = config["shape"]
    shape = package[shape_path.removeprefix("forge.")]
    expected = {
        f"{shape_path}.{name}"
        for name, member in shape.members.items()
        if member.is_function
        and (not name.startswith("_") or name in {"__add__", "__or__", "__sub__", "__and__"})
        and name != "to_ir"
    }
    # Geometry exports are the constructors; diagnostics are not modeling.
    constructors = set(config["constructors"])
    exported = {f"forge.{name}" for name in package.exports or []}
    if constructors != exported - {"forge.ForgeError"}:
        raise ValueError("Unbound public modeling export")
    expected.update(f"{name}.__init__" for name in constructors)
    for name in constructors:
        constructor = package[name.removeprefix("forge.")]
        for method, member in constructor.members.items():
            if member.is_function and not method.startswith("_") and method != "to_ir":
                raise ValueError(f"Unbound primitive-specific operation: {name}.{method}")
    actual = [name for binding in bindings.values() for name in binding["symbols"]]
    if len(actual) != len(set(actual)) or set(actual) != expected:
        raise ValueError("Missing or duplicate public implementation binding")
    for op in operations:
        symbols = bindings[op["id"]]["symbols"]
        if op["form"] == "binary":
            operator_names = {"+": "__add__", "|": "__or__", "-": "__sub__", "&": "__and__"}
            if {s.rsplit(".", 1)[1] for s in symbols} != {
                operator_names[o] for o in op["operators"]
            }:
                raise ValueError(f"Operator binding mismatch: {op['id']}")
        elif len(symbols) != 1:
            raise ValueError(f"Expected one implementation: {op['id']}")
        elif op["form"] == "constructor" and symbols[0] != f"forge.{op['name']}.__init__":
            raise ValueError(f"Constructor name mismatch: {op['id']}")
        elif op["form"] == "method" and symbols[0] != f"{shape_path}.{op['name']}":
            raise ValueError(f"Method name mismatch: {op['id']}")
        for symbol in symbols:
            member = package[symbol.removeprefix("forge.")]
            params = [p for p in member.parameters if p.name != "self"]
            declared = op["parameters"]
            if op["form"] == "binary":
                declared = declared[1:]
            if len(params) != len(declared):
                raise ValueError(f"Parameter count mismatch: {symbol}")
            for param, spec in zip(params, declared, strict=True):
                if (
                    (op["form"] != "binary" and param.name != spec["name"])
                    or str(param.annotation) != spec["type"]
                    or param.kind.value != spec.get("kind", "positional or keyword")
                    or (param.default is None) != ("default" not in spec)
                    or (
                        "default" in spec
                        and ast.literal_eval(str(param.default)) != spec["default"]
                    )
                ):
                    raise ValueError(f"Parameter contract mismatch: {symbol}.{param.name}")
            if op["returns"] != "Shape":
                raise ValueError(f"Unsupported return contract: {op['id']}")
            if op["form"] == "constructor":
                returned = package[symbol.removeprefix("forge.").rsplit(".", 1)[0]]
            else:
                returned = shape.parent[str(member.returns)]
            if returned.canonical_path != shape.canonical_path and not any(
                base.canonical_path == shape.canonical_path for base in returned.mro()
            ):
                raise ValueError(f"Return does not implement Shape: {symbol}")
    return bindings


def generate_modeling(
    step: Path, output: Path, package: Any, inventory: list[dict[str, Any]]
) -> None:
    """Emit public discovery, detailed reference and compact cheatsheet."""
    operations = load_contract(step)
    bindings = validate_bindings(step, package, operations)
    evidence = {entry["symbol"]: entry for entry in inventory}
    for op in operations:
        binding = bindings[op["id"]]
        entry = evidence[binding["evidence"]]
        op["support"] = {
            "Frontend": "available",
            "SolidCraft": binding.get("native", entry["backend_execution"]),
            "Stub": binding.get("stub", entry.get("stub_execution", "not present")),
        }
        op["evidence"] = {
            key: entry[key]
            for key in ("ir_evidence", "execution_evidence", "verification_evidence", "stub_evidence")
            if key in entry and (output / entry[key]).is_file()
        }
        op["implementation"] = [
            {
                "symbol": symbol,
                "source": str(Path(package[symbol.removeprefix("forge.")].filepath).relative_to(step)),
                "line": package[symbol.removeprefix("forge.")].lineno,
            }
            for symbol in binding["symbols"]
        ]
    data = {"schema": 1, "step": step.name, "operations": operations}
    (output / "modeling.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (output / "modeling.md").write_text(render_reference(data), encoding="utf-8")
    (output / "cheatsheet.md").write_text(render_cheatsheet(data), encoding="utf-8")


def render_reference(data: dict[str, Any]) -> str:
    """Render the public CAD API from normalized contract data."""
    lines = ["# Modeling API", "", f"Snapshot: **{_text(data['step'])}**", ""]
    current = None
    for op in data["operations"]:
        category = " / ".join(c["title"] for c in op["categories"])
        if category != current:
            lines.extend([f"## {_text(category)}", ""])
            current = category
        lines.extend(
            [
                f"### {_text(op['name'])} {{#{_anchor(op['id'])}}}",
                "",
                _text(op["description"]),
                "",
                _code(op["syntax"]),
                "",
                "| Parameter | Type | Unit | Default | Description |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for param in op["parameters"]:
            default = str(param["default"]) if "default" in param else "Required"
            description = param["description"] + " " + param.get("constraint", "")
            lines.append(
                "| " + " | ".join(
                    _text(v) for v in (param["name"], param["type"], param.get("unit", "—"), default, description)
                ) + " |"
            )
        lines.extend(["", f"**Returns:** {_text(op['returns'])}. {_text(op['return_description'])}", ""])
        for example in op["examples"]:
            lines.extend([f"**{_text(example['name'])}**", "", _code(example["code"]), ""])
        lines.extend(["**Support**", "", "| Layer | Status |", "| --- | --- |"])
        for name, status in op["support"].items():
            lines.append(f"| {_text(name)} | {_text(status)} |")
        lines.append("")
        for label, path in op["evidence"].items():
            lines.append(f"- [{_text(label.replace('_', ' ').title())}]({path})")
        lines.append("")
    return "\n".join(lines)


def render_cheatsheet(data: dict[str, Any], reference: str = "modeling.md") -> str:
    """Render one compact row per operation, using the same category hierarchy."""
    lines = ["# Modeling cheatsheet", "", f"Snapshot: **{_text(data['step'])}**", ""]
    current = None
    for op in data["operations"]:
        category = " / ".join(c["title"] for c in op["categories"])
        if category != current:
            lines.extend(["", f"## {_text(category)}", "", "| Operation | Syntax | Description |", "| --- | --- | --- |"])
            current = category
        syntax = op["syntax"].replace("\n", " / ").replace("|", r"\|")
        if not re.fullmatch(r"[a-zA-Z0-9_.,=+&|/() \\-]+", syntax):
            raise ValueError(f"Invalid operation syntax: {op['id']}")
        lines.append(
            f"| [{_text(op['name'])}]({reference}#{_anchor(op['id'])}) | "
            f"`{syntax}` | {_text(op['description'])} |"
        )
    lines.extend(["", "## Examples", ""])
    for op in data["operations"]:
        example = op["examples"][0]
        lines.extend([f"**{_text(example['name'])}**", "", _code(example["code"]), ""])
    return "\n".join(lines)


def _syntax(op: dict[str, Any]) -> str:
    names = [p["name"] for p in op["parameters"]]
    if op["form"] == "binary":
        return "\n".join(f"{names[0]} {operator} {names[1]}" for operator in op["operators"])
    params = [
        p["name"] + (f"={p['default']!r}" if "default" in p else "")
        for p in op["parameters"]
    ]
    prefix = "shape." if op["form"] == "method" else ""
    return f"{prefix}{op['name']}({', '.join(params)})"


def _anchor(value: str) -> str:
    if not re.fullmatch(r"[a-z][a-z0-9_-]*(\.[a-z][a-z0-9_-]*)+", value):
        raise ValueError(f"Invalid operation ID: {value}")
    return value.replace(".", "-")


def _text(value: str) -> str:
    return (
        value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        .replace("|", "&#124;").replace("{", "&#123;").replace("}", "&#125;")
        .replace("[", "&#91;").replace("]", "&#93;").replace("\n", " ")
    )


def _code(value: str) -> str:
    value = value.replace("{{", "{\u200b{")
    fence = "`" * max(3, max((len(run) for run in re.findall(r"`+", value)), default=0) + 1)
    return f"{fence}python\n{value.rstrip()}\n{fence}"

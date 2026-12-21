"""Generate a source-only API inventory and human-readable Markdown."""

import ast
import json
from pathlib import Path
from typing import Any

import griffe
import yaml

from forge_dev_tools.evidence import valid_native_evidence, valid_stub_evidence
from forge_dev_tools.layout import package_name, step_name
from forge_dev_tools.modeling_api import (
    _effective_method_members,
    api_metadata_path,
    generate_modeling,
    load_geometry_contract,
)


def generate(step: Path, output: Path) -> None:
    """Extract explicit public symbols and link their concepts and examples."""
    output.mkdir(parents=True, exist_ok=True)
    source = step / "src"
    namespace = package_name(step)
    package: Any = griffe.load(
        namespace,
        search_paths=[source],
        allow_inspection=False,
        resolve_aliases=True,
        docstring_parser=griffe.Parser.google,
    )
    concepts_path = api_metadata_path(step, "api-concepts.yml")
    concept_source = concepts_path.read_text(encoding="utf-8")
    config = yaml.safe_load(concept_source)
    concepts = config["symbols"]
    bindings_path = api_metadata_path(step, "api-bindings.yml")
    bindings = (
        yaml.safe_load(bindings_path.read_text(encoding="utf-8"))
        if bindings_path.is_file()
        else {}
    )
    explicit_enums = bindings.get("explicit_enum_values", False)
    method_owners = {}
    if bindings.get("effective_method_inventory"):
        method_owners = {
            name: package[name.removeprefix(f"{namespace}.")]
            for name in [bindings["shape"], *bindings.get("method_owners", [])]
        }
    for symbol, concept in load_geometry_contract(step).items():
        if symbol in concepts:
            raise ValueError(f"Duplicate geometry concept: {symbol}")
        concepts[symbol] = concept
    for name, target in bindings.get("value_aliases", {}).items():
        if name in concepts:
            raise ValueError(f"Duplicate value alias concept: {name}")
        owner = target.rsplit(".", 1)[0]
        concepts[name] = {
            "concept": concepts[owner]["concept"],
            "group": concepts[owner]["group"],
            "alias_of": target,
        }
    symbols = {f"{namespace}.{name}" for name in package.exports or []}
    for module in ("ir", "forge", *config.get("modules", [])):
        symbols.update(
            f"{namespace}.{module}.{name}" for name in package[module].exports or []
        )
    if set(concepts) != symbols:
        raise ValueError("Concept mapping does not match public exports")
    inventory = []
    reference = ["# API reference", ""]
    overview = ["# API concepts", ""]
    for name in sorted(symbols):
        obj = package[name.removeprefix(f"{namespace}.")]
        concept = concepts[name]
        entry: dict[str, Any] = {
            "symbol": name,
            "canonical_symbol": obj.canonical_path,
            "source": str(Path(obj.filepath).relative_to(step)),
            "line": obj.lineno,
            "description": obj.docstring.value if obj.docstring else "",
            "concept": concept["concept"],
            "group": concept["group"],
            "backend_execution": "not present",
            "members": [],
        }
        if "alias_of" in concept:
            entry["alias_of"] = concept["alias_of"]
        if obj.is_function:
            entry["members"].append(
                {
                    "name": obj.name,
                    "signature": _signature(obj),
                    "description": obj.docstring.value,
                }
            )
        source_members = (
            _effective_method_members(obj, method_owners)
            if name in method_owners
            else obj.members
        )
        members = {
            key: member
            for key, member in source_members.items()
            if not obj.is_module or key in (obj.exports or [])
        }
        for member_name, member in members.items():
            if member_name.startswith("_") and member_name not in {
                "__init__",
                "__add__",
                "__or__",
                "__sub__",
                "__and__",
            }:
                continue
            if member.is_function:
                entry["members"].append(
                    {
                        "name": member_name,
                        "signature": _signature(member),
                        "description": member.docstring.value
                        if member.docstring
                        else "",
                    }
                )
        # Include public annotated attributes, including dataclass fields.
        fields = [
            {"name": key, "type": str(value.annotation)}
            for key, value in members.items()
            if not key.startswith("_") and value.is_attribute and value.annotation
        ]
        if fields:
            entry["fields"] = fields
        if "value_type" in concept:
            entry["value_type"] = concept["value_type"]
            entry["usage"] = concept["usage"]
            for usage in entry["usage"]:
                if not usage["description"].strip():
                    raise ValueError(f"Missing value-type usage description: {name}")
                ast.parse(usage["code"])
            if entry["value_type"] == "enum":
                if not any(str(base).split(".")[-1] == "Enum" for base in obj.bases):
                    raise ValueError(f"Expected an Enum: {name}")
                if explicit_enums or "values" in concept:
                    entry["values"] = _enum_values(obj, concept)
                    entry["description"] = concept["description"]
                else:
                    entry["values"] = [
                        {"name": key, "value": str(value.value)}
                        for key, value in obj.members.items()
                        if not key.startswith("_")
                        and value.is_attribute
                        and value.value is not None
                    ]
            elif entry["value_type"] == "dataclass":
                # Older snapshots have no separate geometry description.
                entry["description"] = concept.get("description", entry["description"])
                if not fields or not any(
                    "dataclass" in str(item.value) for item in obj.decorators
                ):
                    raise ValueError(f"Expected an annotated dataclass: {name}")
                parameters = [f"{field['name']}: {field['type']}" for field in fields]
                entry["constructor"] = (
                    f"{name.rsplit('.', 1)[-1]}({', '.join(parameters)})"
                )
            else:
                raise ValueError(f"Unknown value type: {name}")
        if "example" in concept:
            example = step / concept["example"]
            if not example.is_file():
                raise ValueError(f"Missing example: {example}")
            entry["example"] = concept["example"]
            entry["ir_evidence"] = concept["ir_evidence"]
        if "execution_evidence" in concept:
            entry["execution_evidence"] = concept["execution_evidence"]
            entry["verification_evidence"] = concept["verification_evidence"]
            entry["backend_execution"] = "not verified"
            verification = output / entry["verification_evidence"]
            execution = output / entry["execution_evidence"]
            if valid_native_evidence(execution, verification):
                entry["backend_execution"] = "observed"
        if "stub_evidence" in concept:
            entry["stub_evidence"] = concept["stub_evidence"]
            entry["stub_execution"] = "not verified"
            stub = output / entry["stub_evidence"]
            if stub.is_file() and valid_stub_evidence(stub):
                entry["stub_execution"] = "simulated"
        inventory.append(entry)
        reference.extend([f"## {name}", "", entry["description"], ""])
        for member in entry["members"]:
            reference.extend(
                [f"### `{member['signature']}`", "", member["description"], ""]
            )
        for field in entry.get("fields", []):
            reference.append(f"- `{field['name']}: {field['type']}`")
        overview.extend(
            [
                f"## {concept['group']}: `{name}`",
                "",
                entry["description"],
                "",
                f"Backend execution: {entry['backend_execution']}.",
                "",
            ]
        )
        if "example" in entry:
            overview.extend(
                [
                    "```python",
                    (step / entry["example"]).read_text(encoding="utf-8").rstrip(),
                    "```",
                    "",
                    f"[IR evidence]({entry['ir_evidence']})",
                    "",
                ]
            )
        if "stub_execution" in entry:
            overview.extend([f"Stub execution: {entry['stub_execution']}.", ""])
            if entry["stub_execution"] == "simulated":
                overview.extend([f"[Simulated trace]({entry['stub_evidence']})", ""])
        if entry["backend_execution"] == "observed":
            overview.extend(
                [
                    f"[Execution trace]({entry['execution_evidence']})",
                    f"[Geometry verification]({entry['verification_evidence']})",
                    "",
                ]
            )
    (output / "api.json").write_text(
        json.dumps(
            {"schema": 1, "step": step_name(step), "symbols": inventory}, indent=2
        )
        + "\n",
        encoding="utf-8",
    )
    (output / "reference.md").write_text("\n".join(reference), encoding="utf-8")
    (output / "concepts.md").write_text("\n".join(overview), encoding="utf-8")
    if (step / "api/modeling").is_dir():
        generate_modeling(step, output, package, inventory)


def _signature(member: Any) -> str:
    parameters = [
        f"{param.name}: {param.annotation}" if param.annotation else param.name
        for param in member.parameters
        if param.name != "self"
    ]
    signature = f"{member.name}({', '.join(parameters)})"
    return f"{signature} -> {member.returns}" if member.returns else signature


def _enum_values(obj: Any, concept: dict[str, Any]) -> list[dict[str, Any]]:
    """Check declared enum members and aliases against source without importing it."""
    declared = concept.get("values")
    if not isinstance(declared, list) or not concept.get("description"):
        raise ValueError(f"Missing explicit enum contract: {obj.name}")
    observed: dict[str, tuple[Any, str | None]] = {}
    for key, member in obj.members.items():
        if key.startswith("_") or not member.is_attribute or member.value is None:
            continue
        expression = str(member.value)
        alias = expression if expression in observed else None
        value = observed[alias][0] if alias else ast.literal_eval(expression)
        observed[key] = (value, alias)
    names = [entry["name"] for entry in declared]
    if len(names) != len(set(names)) or set(names) != set(observed):
        raise ValueError(f"Enum members differ from source: {obj.name}")
    for entry in declared:
        expected = observed[entry["name"]]
        if (
            (entry["value"], entry.get("alias_of")) != expected
            or type(entry["value"]) is not type(expected[0])
            or not isinstance(entry.get("description"), str)
            or not entry["description"].strip()
        ):
            raise ValueError(
                f"Enum member differs from source: {obj.name}.{entry['name']}"
            )
    return declared

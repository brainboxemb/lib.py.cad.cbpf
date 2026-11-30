"""Generate a source-only API inventory and human-readable Markdown."""

import json
from pathlib import Path
from typing import Any

import griffe
import yaml


def generate(step: Path, output: Path) -> None:
    """Extract explicit public symbols and link their concepts and examples."""
    source = step / "src"
    package: Any = griffe.load(
        "forge",
        search_paths=[source],
        allow_inspection=False,
        resolve_aliases=True,
        docstring_parser=griffe.Parser.google,
    )
    concept_source = (step / "api-concepts.yml").read_text(encoding="utf-8")
    concepts = yaml.safe_load(concept_source)["symbols"]
    symbols = {f"forge.{name}" for name in package.exports or []}
    for module in ("ir", "engine"):
        symbols.update(
            f"forge.{module}.{name}" for name in package[module].exports or []
        )
    if set(concepts) != symbols:
        raise ValueError("Concept mapping does not match public exports")
    inventory = []
    reference = ["# API reference", ""]
    overview = ["# API concepts", ""]
    for name in sorted(symbols):
        obj = package[name.removeprefix("forge.")]
        concept = concepts[name]
        entry: dict[str, Any] = {
            "symbol": name,
            "canonical_symbol": obj.canonical_path,
            "source": str(Path(obj.filepath).relative_to(step)),
            "line": obj.lineno,
            "description": obj.docstring.value,
            "concept": concept["concept"],
            "group": concept["group"],
            "backend_execution": "not present",
            "members": [],
        }
        for member_name, member in obj.members.items():
            if member_name != "__init__" and member_name.startswith("_"):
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
            for key, value in obj.members.items()
            if not key.startswith("_") and value.is_attribute and value.annotation
        ]
        if fields:
            entry["fields"] = fields
        if "example" in concept:
            example = step / concept["example"]
            if not example.is_file():
                raise ValueError(f"Missing example: {example}")
            entry["example"] = concept["example"]
            entry["ir_evidence"] = concept["ir_evidence"]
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
                "Backend execution: not present in this step.",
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
    output.mkdir(parents=True, exist_ok=True)
    (output / "api.json").write_text(
        json.dumps({"schema": 1, "step": step.name, "symbols": inventory}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    (output / "reference.md").write_text("\n".join(reference), encoding="utf-8")
    (output / "concepts.md").write_text("\n".join(overview), encoding="utf-8")


def _signature(member: Any) -> str:
    parameters = [
        f"{param.name}: {param.annotation}" if param.annotation else param.name
        for param in member.parameters
        if param.name != "self"
    ]
    signature = f"{member.name}({', '.join(parameters)})"
    return f"{signature} -> {member.returns}" if member.returns else signature

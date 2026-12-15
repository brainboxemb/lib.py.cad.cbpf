"""Validate and render the independent public modeling contract."""

import ast
import json
import re
from pathlib import Path
from typing import Any

import yaml

from forge_dev_tools.evidence import valid_native_evidence, valid_stub_evidence
from forge_dev_tools.layout import package_name, step_name
from forge_dev_tools.modeling_render import (
    operation_anchor,
    render_cheatsheet,
    render_reference,
)
from forge_dev_tools.specifications import generate_specifications


def api_metadata_path(step: Path, name: str) -> Path:
    """Resolve API-owned metadata or its original immutable snapshot path."""
    current = step / "api" / name
    legacy = step / name
    if legacy.is_file():
        if current.exists():
            raise ValueError(f"Mixed current and historical API metadata: {name}")
        return legacy
    return current


def load_contract(step: Path) -> list[dict[str, Any]]:
    """Discover categorized operations, independently of implementation."""
    root = step / "api/modeling"
    operations = []
    for path in sorted(root.rglob("*.yml")):
        if path.name == "_category.yml" or path.parent == root / "geometry":
            continue
        op = _load_yaml(path)
        relative = path.relative_to(root).with_suffix("")
        if op["id"] != ".".join(relative.parts):
            raise ValueError(f"Operation ID does not match path: {path}")
        operation_anchor(op["id"])
        categories = []
        for parent in reversed(relative.parents):
            if parent == Path("."):
                continue
            category = _load_yaml(root / parent / "_category.yml")
            categories.append({"id": parent.as_posix(), **category})
        if not categories:
            raise ValueError(f"Uncategorized operation: {path}")
        op["categories"] = categories
        op["syntax"] = _syntax(op)
        if not op["examples"] or not op["description"] or not op["return_description"]:
            raise ValueError(f"Incomplete public contract: {path}")
        if "summary" in op or "usage" in op:
            if not isinstance(op.get("summary"), str) or not op["summary"].strip():
                raise ValueError(f"Missing operation summary: {path}")
            if not op.get("usage"):
                raise ValueError(f"Missing operation usage: {path}")
            for usage in op["usage"]:
                if not usage["description"].strip() or not usage["code"].strip():
                    raise ValueError(f"Incomplete usage: {path}")
                ast.parse(usage["code"])
        for example in op["examples"]:
            if ("code" in example) == ("file" in example):
                raise ValueError(f"Example must have exactly one code or file: {path}")
            if "catalog_category" in example:
                category_id = example["catalog_category"]
                if (
                    "file" not in example
                    or not isinstance(category_id, str)
                    or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", category_id)
                ):
                    raise ValueError(f"Invalid example catalog category: {path}")
            if "file" in example:
                source = (step / example["file"]).resolve()
                if not source.is_relative_to((step / "examples").resolve()):
                    raise ValueError(f"Example file outside examples: {source}")
                example["code"] = source.read_text(encoding="utf-8")
            if ("expected" in example) == ("expected_file" in example):
                raise ValueError(f"Expected exactly one IR fixture: {path}")
            if "expected_file" in example:
                fixture = (step / example["expected_file"]).resolve()
                if not fixture.is_relative_to((step / "examples").resolve()):
                    raise ValueError(f"Expected IR outside examples: {fixture}")
                example["expected"] = _load_yaml(fixture)
            if (
                not example["code"]
                or not isinstance(example["expected"], dict)
                or example["expected"].get("type") != "model"
                or not isinstance(example["expected"].get("objects"), list)
            ):
                raise ValueError(f"Example lacks code or valid expected IR: {path}")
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


def load_geometry_contract(step: Path) -> dict[str, dict[str, Any]]:
    """Read the public value-type contracts alongside modeling operations."""
    namespace = package_name(step)
    root = step / "api/modeling/geometry"
    if not root.is_dir():
        return {}
    category = _load_yaml(root / "_category.yml")
    if category["title"] != "Geometry":
        raise ValueError("Invalid Geometry category")
    concepts = {}
    for path in sorted(root.glob("*.yml")):
        if path.name == "_category.yml":
            continue
        spec = _load_yaml(path)
        symbol = spec.pop("symbol")
        identifier = spec.pop("id")
        if (
            identifier != f"geometry.{path.stem}"
            or symbol != f"{namespace}.{symbol.rsplit('.', 1)[-1]}"
            or symbol.rsplit(".", 1)[-1].lower() != path.stem
            or symbol in concepts
            or spec.get("value_type") not in {"enum", "dataclass"}
            or not spec.get("usage")
        ):
            raise ValueError(f"Invalid geometry contract: {path}")
        concepts[symbol] = {"concept": identifier, **spec}
    return concepts


def specification_api_ids(step: Path, operations: list[dict[str, Any]]) -> set[str]:
    """Resolve canonical operation and geometry IDs from existing API contracts."""
    return {op["id"] for op in operations} | {
        concept["concept"] for concept in load_geometry_contract(step).values()
    }


def _effective_method_members(
    owner: Any, owners: dict[str, Any]
) -> dict[str, Any]:
    """Include internal-base methods without re-listing public ancestor methods.

    A direct override is a new binding even if a public ancestor has the
    same name. An inherited implementation is only omitted when that exact
    implementation is already exposed by a documented public ancestor.
    """
    public = {item.canonical_path for item in owners.values()}
    ancestors = [
        base
        for base in owner.mro()
        if base.canonical_path in public
        and base.canonical_path != owner.canonical_path
    ]
    members = dict(owner.members)
    for name, member in owner.all_members.items():
        if name in members or not member.is_function:
            continue
        if any(
            name in base.all_members
            and base.all_members[name].canonical_path == member.canonical_path
            for base in ancestors
        ):
            continue
        members[name] = member
    return members


def validate_bindings(
    step: Path, package: Any, operations: list[dict[str, Any]]
) -> dict[str, Any]:
    """Check declared operations against actual source signatures."""
    namespace = package_name(step)
    config = _load_yaml(api_metadata_path(step, "api-bindings.yml"))
    bindings = config["operations"]
    if set(bindings) != {op["id"] for op in operations}:
        raise ValueError("Public operations and implementation bindings differ")
    shape_path = config["shape"]
    owner_paths = [shape_path, *config.get("method_owners", [])]
    owners = {path: package[path.removeprefix(f"{namespace}.")] for path in owner_paths}
    effective_inventory = config.get("effective_method_inventory", False)
    method_members = {
        path: (
            _effective_method_members(owner, owners)
            if effective_inventory
            else owner.members
        )
        for path, owner in owners.items()
    }
    expected = {
        f"{path}.{name}"
        for path, members in method_members.items()
        for name, member in members.items()
        if member.is_function
        and (
            not name.startswith("_")
            or name in {"__add__", "__or__", "__sub__", "__and__"}
        )
        and name != "to_ir"
    }
    # Geometry exports are the constructors; diagnostics are not modeling.
    constructors = set(config["constructors"])
    exported = {f"{namespace}.{name}" for name in package.exports or []}
    auxiliary = set(config.get("auxiliary_types", []))
    decorators = set(config.get("decorators", []))
    functions = set(config.get("functions", []))
    function_modules = set(config.get("function_modules", []))
    module_functions = {
        f"{name}.{member}"
        for name in function_modules
        for member in package[name.removeprefix(f"{namespace}.")].exports or []
    }
    if not module_functions <= functions:
        raise ValueError("Unbound module function export")
    result_types = set(config.get("result_types", []))
    aliases = config.get("value_aliases", {})
    for name, target in aliases.items():
        owner, _, member = target.rpartition(".")
        if (
            owner not in auxiliary
            or name in constructors | auxiliary | decorators | result_types | functions
            or name in function_modules
            or not name.startswith(f"{namespace}.")
            or not package[name.removeprefix(f"{namespace}.")].is_attribute
            or not package[owner.removeprefix(f"{namespace}.")][member].is_attribute
            or str(package[name.removeprefix(f"{namespace}.")].value)
            != target.removeprefix(f"{namespace}.")
        ):
            raise ValueError(f"Invalid public value alias: {name}")
    if (
        constructors & auxiliary
        or decorators & (constructors | auxiliary)
        or functions & (constructors | auxiliary | decorators | result_types)
        or result_types & (constructors | auxiliary | decorators)
        or not result_types <= set(owners)
        or function_modules
        & (constructors | auxiliary | decorators | result_types | functions)
        or constructors
        | auxiliary
        | decorators
        | result_types
        | (functions - module_functions)
        | function_modules
        | set(aliases)
        != exported - {f"{namespace}.ForgeError"}
    ):
        raise ValueError("Unbound public modeling export")
    expected.update(f"{name}.__init__" for name in constructors)
    expected.update(decorators)
    expected.update(functions)
    expected.update(config.get("properties", []))
    for name in constructors:
        constructor = package[name.removeprefix(f"{namespace}.")]
        if name in owners:
            continue
        for method, member in constructor.members.items():
            if member.is_function and not method.startswith("_") and method != "to_ir":
                raise ValueError(
                    f"Unbound primitive-specific operation: {name}.{method}"
                )
    actual = [name for binding in bindings.values() for name in binding["symbols"]]
    if len(actual) != len(set(actual)) or set(actual) != expected:
        raise ValueError("Missing or duplicate public implementation binding")
    for op in operations:
        binding = bindings[op["id"]]
        owner_path = binding.get("owner", shape_path)
        if owner_path not in owners:
            raise ValueError(f"Undeclared method owner: {owner_path}")
        symbols = binding["symbols"]
        if op["form"] == "binary":
            operator_names = {
                "+": "__add__",
                "|": "__or__",
                "-": "__sub__",
                "&": "__and__",
            }
            if {s.rsplit(".", 1)[1] for s in symbols} != {
                operator_names[o] for o in op["operators"]
            }:
                raise ValueError(f"Operator binding mismatch: {op['id']}")
        elif len(symbols) != 1:
            raise ValueError(f"Expected one implementation: {op['id']}")
        elif (
            op["form"] == "constructor"
            and symbols[0] != f"{namespace}.{op['name']}.__init__"
        ):
            raise ValueError(f"Constructor name mismatch: {op['id']}")
        elif op["form"] == "decorator" and (
            symbols[0] != f"{namespace}.{op['name']}" or symbols[0] not in decorators
        ):
            raise ValueError(f"Decorator name mismatch: {op['id']}")
        elif op["form"] == "function" and (
            symbols[0] != f"{namespace}.{op['name']}" or symbols[0] not in functions
        ):
            raise ValueError(f"Function name mismatch: {op['id']}")
        elif op["form"] == "method" and symbols[0] != f"{owner_path}.{op['name']}":
            raise ValueError(f"Method name mismatch: {op['id']}")
        for symbol in symbols:
            member = (
                method_members[owner_path][op["name"]]
                if effective_inventory and op["form"] == "method"
                else package[symbol.removeprefix(f"{namespace}.")]
            )
            if op["form"] == "property":
                if (
                    symbol != f"{owner_path}.{op['name']}"
                    or not member.is_attribute
                    or "property" not in member.labels
                    or op["parameters"]
                    or str(member.annotation) != op["returns"]
                ):
                    raise ValueError(f"Property contract mismatch: {symbol}")
                continue
            params = [p for p in member.parameters if p.name != "self"]
            declared = op["parameters"]
            if op["form"] == "binary":
                declared = declared[1:]
            _validate_parameters(params, declared, symbol, op["form"] == "binary")
            if "overloads" in op:
                overloads = getattr(member, "overloads", None) or []
                declared_overloads = op["overloads"]
                if len(overloads) != len(declared_overloads):
                    raise ValueError(f"Overload count mismatch: {symbol}")
                for overload, specs in zip(overloads, declared_overloads, strict=True):
                    _validate_parameters(
                        [p for p in overload.parameters if p.name != "self"],
                        specs,
                        symbol,
                        False,
                    )
                    annotation = str(overload.returns)
                    if annotation == "Self" and effective_inventory:
                        annotation = owner_path.rsplit(".", 1)[-1]
                    if annotation != op["returns"]:
                        raise ValueError(f"Overload return mismatch: {symbol}")
            if op["form"] == "function":
                if (
                    not member.is_function
                    or str(member.returns) != op["returns"]
                    or binding.get("value_return") != op["returns"]
                ):
                    raise ValueError(f"Function return mismatch: {symbol}")
                continue
            if "value_return" in binding:
                annotation = binding["value_return"]
                if (
                    op["form"] != "method"
                    or annotation != "tuple[str, ...]"
                    or str(member.returns) != annotation
                    or op["returns"] != annotation
                ):
                    raise ValueError(f"Value return contract mismatch: {symbol}")
                continue
            return_path = binding.get("return_type", shape_path)
            if return_path not in owners and return_path not in constructors:
                raise ValueError(f"Undeclared return type: {return_path}")
            expected_return = package[return_path.removeprefix(f"{namespace}.")]
            if op["returns"] != return_path.rsplit(".", 1)[-1]:
                raise ValueError(f"Unsupported return contract: {op['id']}")
            if op["form"] == "decorator":
                factory = (
                    f"ComponentFactory[{op['returns']}]"
                    if binding.get("decorator_factory_protocol") is True
                    else f"Callable[..., {op['returns']}]"
                )
                expected_annotation = (
                    f"{factory} | Callable[[type], {factory}]"
                    if binding.get("decorator_factory") is True
                    else factory
                )
                if not member.is_function or str(member.returns) != expected_annotation:
                    raise ValueError(f"Decorator factory return mismatch: {symbol}")
                continue
            if op["form"] == "constructor":
                returned = package[
                    symbol.removeprefix(f"{namespace}.").rsplit(".", 1)[0]
                ]
            elif str(member.returns) == "Self":
                returned = owners[owner_path]
            else:
                canonical_owner = package[
                    owners[owner_path].canonical_path.removeprefix(f"{namespace}.")
                ]
                returned = canonical_owner.parent[str(member.returns)]
            if returned.canonical_path != expected_return.canonical_path and not any(
                base.canonical_path == expected_return.canonical_path
                for base in returned.mro()
            ):
                raise ValueError(f"Return does not implement {op['returns']}: {symbol}")
    return bindings


def generate_modeling(
    step: Path, output: Path, package: Any, inventory: list[dict[str, Any]]
) -> None:
    """Emit public discovery, detailed reference and compact cheatsheet."""
    namespace = package_name(step)
    operations = load_contract(step)
    bindings = validate_bindings(step, package, operations)
    evidence = {entry["symbol"]: entry for entry in inventory}
    config = _load_yaml(api_metadata_path(step, "api-bindings.yml"))
    for op in operations:
        binding = bindings[op["id"]]
        entry = evidence[binding["evidence"]]
        if "evidence_case" in binding:
            case = binding["evidence_case"]
            if (
                not isinstance(case, str)
                or not case.isidentifier()
                or not any(
                    example.get("file") == f"examples/{case}/model.py"
                    for example in op["examples"]
                )
            ):
                raise ValueError(f"Unbound operation evidence case: {case}")
            entry = _case_evidence(output, case)
        op["support"] = {
            "Frontend": "available",
            "SolidCraft": binding.get("native", entry["backend_execution"]),
            "Stub": binding.get("stub", entry.get("stub_execution", "not present")),
        }
        op["evidence"] = {
            key: entry[key]
            for key in (
                "ir_evidence",
                "execution_evidence",
                "verification_evidence",
                "stub_evidence",
            )
            if key in entry and (output / entry[key]).is_file()
        }
        for index, example in enumerate(op["examples"], start=1):
            path = f"../api-examples/{op['id']}/{index}.json"
            if (output / path).is_file():
                op["evidence"][f"example_{index}_ir"] = path
        implementations = []
        for symbol in binding["symbols"]:
            owner_path, _, name = symbol.rpartition(".")
            member = (
                package[owner_path.removeprefix(f"{namespace}.")].all_members[name]
                if config.get("effective_method_inventory") and op["form"] == "method"
                else package[symbol.removeprefix(f"{namespace}.")]
            )
            implementations.append(
                {
                    "symbol": symbol,
                    "source": str(Path(member.filepath).relative_to(step)),
                    "line": member.lineno,
                }
            )
        op["implementation"] = implementations
    data = {"schema": 1, "step": step_name(step), "operations": operations}
    auxiliary = set(config.get("auxiliary_types", []))
    types = [entry for entry in inventory if "value_type" in entry]
    if {entry["symbol"] for entry in types} != auxiliary:
        raise ValueError("Geometry type documentation must match auxiliary exports")
    if types:
        data["geometry_types"] = [
            {
                **entry,
                "name": entry["symbol"].rsplit(".", 1)[-1],
            }
            for entry in types
        ]
    generate_specifications(step, output, specification_api_ids(step, operations))
    (output / "modeling.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf-8"
    )
    (output / "modeling.md").write_text(render_reference(data), encoding="utf-8")
    (output / "cheatsheet.md").write_text(render_cheatsheet(data), encoding="utf-8")


def _load_yaml(path: Path) -> Any:
    """Parse data with LibYAML's safe loader when available."""
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    return yaml.load(path.read_text(encoding="utf-8"), Loader=loader)


def _case_evidence(output: Path, case: str) -> dict[str, Any]:
    prefix = f"../examples/{case}"
    stub = f"../examples/stub_{case}/execution.json"
    native = valid_native_evidence(
        output / f"{prefix}/execution.json", output / f"{prefix}/verification.json"
    )
    simulated = (output / stub).is_file() and valid_stub_evidence(output / stub)
    return {
        "backend_execution": "observed" if native else "not verified",
        "stub_execution": "simulated" if simulated else "not verified",
        "ir_evidence": f"{prefix}/ir.json",
        "execution_evidence": f"{prefix}/execution.json",
        "verification_evidence": f"{prefix}/verification.json",
        "stub_evidence": stub,
    }


def _validate_parameters(
    params: list[Any], declared: list[dict[str, Any]], symbol: str, binary: bool
) -> None:
    if len(params) != len(declared):
        raise ValueError(f"Parameter count mismatch: {symbol}")
    for param, spec in zip(params, declared, strict=True):
        default = param.default
        if (param.kind.value == "variadic positional" and str(default) == "()") or (
            param.kind.value == "variadic keyword" and str(default) == "{}"
        ):
            default = None
        if (
            (not binary and param.name != spec["name"])
            or str(param.annotation) != spec["type"]
            or param.kind.value != spec.get("kind", "positional or keyword")
            or (default is None) != ("default" not in spec)
            or ("default" in spec and not _default_matches(str(default), spec))
        ):
            raise ValueError(f"Parameter contract mismatch: {symbol}.{param.name}")


def _default_matches(actual: str, spec: dict[str, Any]) -> bool:
    if spec.get("default_kind") == "symbol":
        expected = spec["default"]
        if not isinstance(expected, str) or not all(
            part.isidentifier() for part in expected.split(".")
        ):
            raise ValueError("Invalid symbolic default")
        return actual == expected
    if spec.get("default_kind") == "tuple":
        expected = spec["default"]
        if not isinstance(expected, list):
            raise ValueError("Tuple default requires a YAML sequence")
        value = ast.literal_eval(actual)
        return isinstance(value, tuple) and value == tuple(expected)
    return ast.literal_eval(actual) == spec["default"]


def _syntax(op: dict[str, Any]) -> str:
    if op.get("overloads"):
        return "\n".join(
            _syntax({**op, "parameters": params, "overloads": []})
            for params in op["overloads"]
        )
    if op["form"] == "property":
        return f"{op.get('receiver', 'shape')}.{op['name']}"
    names = [p["name"] for p in op["parameters"]]
    if op["form"] == "binary":
        return "\n".join(
            f"{names[0]} {operator} {names[1]}" for operator in op["operators"]
        )
    params = []
    keyword_only = False
    for p in op["parameters"]:
        if p.get("kind") == "keyword-only" and not keyword_only:
            params.append("*")
            keyword_only = True
        default = ""
        if "default" in p:
            value = p["default"]
            if p.get("default_kind") == "tuple":
                value = tuple(value)
            default = (
                f"={value}" if p.get("default_kind") == "symbol" else f"={value!r}"
            )
        star = {"variadic positional": "*", "variadic keyword": "**"}.get(
            p.get("kind"), ""
        )
        params.append(star + p["name"] + default)
    prefix = f"{op.get('receiver', 'shape')}." if op["form"] == "method" else ""
    return f"{prefix}{op['name']}({', '.join(params)})"

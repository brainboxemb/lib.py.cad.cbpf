import json
import os
import time
from pathlib import Path

import griffe
import pytest
import yaml

from forge_dev_tools.documentation import generate
from forge_dev_tools.modeling_api import _load_yaml, load_contract, validate_bindings
from forge_dev_tools.modeling_render import render_cheatsheet, render_reference
from forge_dev_tools.pages.generator import _modeling_pages

ROOT = Path(__file__).resolve().parents[2]


def _contract_steps() -> list[Path]:
    scope = os.environ.get("FORGE_CONTRACT_SCOPE", "all")
    assert scope in {"all", "active"}
    if scope == "active":
        step = Path(os.environ["FORGE_STEP"]).resolve()
        assert step.parent == ROOT and step.is_dir()
        steps = [step]
    else:
        steps = sorted(ROOT.glob("step[0-9][0-9][0-9][0-9]"))
    return [step for step in steps if (step / "api/modeling").is_dir()]


@pytest.mark.parametrize("step", _contract_steps(), ids=lambda step: step.name)
def test_real_contracts_and_bindings(step: Path, capsys) -> None:
    started = time.perf_counter()
    operations = load_contract(step)
    parsed = time.perf_counter()
    package = griffe.load(
        "forge",
        search_paths=[step / "src"],
        allow_inspection=False,
        resolve_aliases=True,
    )
    loaded = time.perf_counter()
    validate_bindings(step, package, operations)
    checked = time.perf_counter()
    if step.name <= "step0010":
        assert operations[0]["id"] == "primitives.box"
    elif step.name <= "step0027":
        assert operations[0]["id"] == "primitives2d.circle"
    else:
        assert operations[0]["id"] == "primitives2d.arc-by"
    if step.name <= "step0007":
        assert operations[0]["syntax"] == "Box(length, width, height)"
    elif step.name == "step0008":
        assert operations[0]["syntax"] == (
            "Box(length, width, height, *, anchor=Anchor.CENTER)"
        )
    with capsys.disabled():
        print(
            f"API contract {step.name}: YAML {parsed - started:.3f}s, "
            f"Griffe {loaded - parsed:.3f}s, bindings {checked - loaded:.3f}s"
        )


@pytest.mark.parametrize(
    "source",
    [
        "name: example\nvalues: [null, true, 1, 1.0, '1']\n",
        "base: &base {x: 2}\ncopy: {<<: *base, y: 3}\n",
        "text: |\n  a\n  b\n",
    ],
)
def test_safe_yaml_loader_equivalence(tmp_path, source):
    path = tmp_path / "contract.yml"
    path.write_text(source, encoding="utf-8")
    assert repr(_load_yaml(path)) == repr(yaml.safe_load(source))


def test_safe_yaml_loader_fallback(tmp_path, monkeypatch):
    path = tmp_path / "contract.yml"
    path.write_text("value: [1, null, true]\n", encoding="utf-8")
    monkeypatch.delattr(yaml, "CSafeLoader", raising=False)
    assert _load_yaml(path) == {"value": [1, None, True]}


@pytest.mark.parametrize("source", ["!!python/object:example.Example {}", "x: ["])
def test_safe_yaml_loader_rejects_unsafe_or_malformed(tmp_path, source):
    path = tmp_path / "contract.yml"
    path.write_text(source, encoding="utf-8")
    with pytest.raises(yaml.YAMLError):
        _load_yaml(path)


def test_real_yaml_corpus_parity(capsys):
    """One-time migration proof; remove only after the actual corpus passes."""
    assert yaml.__with_libyaml__, "Migration proof requires LibYAML"
    seen: set[Path] = set()
    reference_seconds = 0.0
    candidate_seconds = 0.0

    def compare(path):
        nonlocal reference_seconds, candidate_seconds
        if path in seen:
            return None
        seen.add(path)
        source = path.read_text(encoding="utf-8")
        started = time.perf_counter()
        reference = yaml.safe_load(source)
        reference_seconds += time.perf_counter() - started
        started = time.perf_counter()
        candidate = yaml.load(source, Loader=yaml.CSafeLoader)
        candidate_seconds += time.perf_counter() - started
        assert repr(candidate) == repr(reference), str(path)
        return reference

    steps = [
        step
        for step in sorted(ROOT.glob("step[0-9][0-9][0-9][0-9]"))
        if (step / "api/modeling").is_dir()
    ]
    assert steps
    for step in steps:
        root = step / "api/modeling"
        compare(step / "api-bindings.yml")
        for path in sorted(root.rglob("*.yml")):
            data = compare(path)
            if path.name == "_category.yml" or path.parent == root / "geometry":
                continue
            for example in data["examples"]:
                if "expected_file" in example:
                    compare((step / example["expected_file"]).resolve())
    with capsys.disabled():
        print(
            f"YAML corpus parity: {len(steps)} snapshots, {len(seen)} files; "
            f"SafeLoader {reference_seconds:.3f}s, "
            f"CSafeLoader {candidate_seconds:.3f}s"
        )


def test_s4_contract_outputs(tmp_path: Path) -> None:
    step = ROOT / "step0004"
    if not (step / "api/modeling").is_dir():
        pytest.skip("S4 not present")
    operations = load_contract(step)
    assert [op["id"] for op in operations] == [
        "primitives.box",
        "transformations.move",
        "booleans.union",
    ]
    for op in operations:
        op["support"] = {"Frontend": "available", "SolidCraft": "not verified"}
        op["evidence"] = {}
    data = {"schema": 1, "step": step.name, "operations": operations}
    reference = render_reference(data)
    cheatsheet = render_cheatsheet(data)
    for op in operations:
        assert op["examples"][0]["code"].strip() in reference
        assert op["examples"][0]["code"].strip() in cheatsheet
        assert op["id"].replace(".", "-") in reference
    assert "shape.move(x=0, y=0, z=0)" in reference
    assert "shape.move(x=0, y=0, z=0)" in cheatsheet
    for private in ("BoxIR", "__init__", "__add__", "to_ir", "ForgeError"):
        assert private not in reference + cheatsheet
    assert json.loads(json.dumps(data)) == data
    _modeling_pages(tmp_path, data)
    for category in ("primitives", "transformations", "booleans"):
        assert (tmp_path / "api" / category / "_index.md").is_file()
    root = (tmp_path / "api/_index.md").read_text(encoding="utf-8")
    assert "[Primitives](primitives/)" in root
    assert "shape.move(x=0, y=0, z=0)" in root
    cheat = (tmp_path / "cheatsheet/index.md").read_text(encoding="utf-8")
    assert "../api/#transformations-move" in cheat


def test_contract_signature_mismatch() -> None:
    step = ROOT / "step0004"
    if not (step / "api/modeling").is_dir():
        pytest.skip("S4 not present")
    operations = load_contract(step)
    operations[1]["parameters"][0]["default"] = 42
    package = griffe.load(
        "forge",
        search_paths=[step / "src"],
        allow_inspection=False,
        resolve_aliases=True,
    )
    with pytest.raises(ValueError, match="Parameter contract mismatch"):
        validate_bindings(step, package, operations)


def test_s5_readable_contract() -> None:
    step = ROOT / "step0005"
    if not (step / "api/modeling").is_dir():
        pytest.skip("S5 not present")
    operations = load_contract(step)
    for op in operations:
        assert op["summary"] and op["usage"]
        for example in op["examples"]:
            assert example["expected_file"].endswith("expected-ir.yml")
            assert example["expected"]["type"] == "model"
        op["support"] = {"Frontend": "available"}
        op["evidence"] = {}
    data = {"schema": 1, "step": step.name, "operations": operations}
    reference = render_reference(data)
    cheatsheet = render_cheatsheet(data)
    assert "**Usage**" in reference
    assert "model = a + b + c" in reference
    assert "Combine shapes into a single geometry." in cheatsheet
    assert "This is not a group" not in cheatsheet


@pytest.mark.parametrize(
    ("expected_line", "message"),
    [
        ("expected_file: ../outside.yml", "Expected IR outside examples"),
        (
            "expected: {type: model, objects: []}\n"
            "    expected_file: examples/expected-ir.yml",
            "Expected exactly one IR fixture",
        ),
    ],
)
def test_invalid_expected_fixture(tmp_path: Path, expected_line, message) -> None:
    category = tmp_path / "api/modeling/primitives"
    category.mkdir(parents=True)
    (category / "_category.yml").write_text(
        "title: Primitives\norder: 10\n", encoding="utf-8"
    )
    (category / "box.yml").write_text(
        "id: primitives.box\nname: Box\nform: constructor\n"
        "description: Box.\nreturn_description: Shape.\n"
        "parameters: []\nexamples:\n  - name: Example\n"
        "    code: model = Box(1, 2, 3)\n"
        f"    {expected_line}\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match=message):
        load_contract(tmp_path)


def test_s7_geometry_reference(tmp_path: Path) -> None:
    step = ROOT / "step0007"
    if not step.is_dir():
        pytest.skip("S7 not present")
    assert {path.stem for path in (step / "api/modeling/geometry").glob("*.yml")} == {
        "_category",
        "axis",
        "vector",
    }
    generate(step, tmp_path)
    data = json.loads((tmp_path / "modeling.json").read_text(encoding="utf-8"))
    axis, vector = data["geometry_types"]
    assert axis["name"] == "Axis"
    assert [member["name"] for member in axis["values"]] == ["X", "Y", "Z"]
    assert vector["constructor"] == "Vector(x: float, y: float, z: float)"
    assert [field["name"] for field in vector["fields"]] == ["x", "y", "z"]
    assert "unit_vector" in {member["name"] for member in vector["members"]}
    _modeling_pages(tmp_path, data)
    api = tmp_path / "api"
    root = (api / "_index.md").read_text(encoding="utf-8")
    assert "[Geometry](geometry/)" in root
    assert "[Axis](geometry/#geometry-axis)" in root
    primitives = (api / "primitives/_index.md").read_text(encoding="utf-8")
    assert "[Vector](../geometry/#geometry-vector)" in primitives
    axis_page = (api / "geometry/axis/index.md").read_text(encoding="utf-8")
    assert "Axis.X" in axis_page and "Axis.unit_vector" in axis_page
    vector_page = (api / "geometry/vector/index.md").read_text(encoding="utf-8")
    assert "Vector(x: float, y: float, z: float)" in vector_page
    assert "not angles" in vector_page
    cheat = (tmp_path / "cheatsheet/index.md").read_text(encoding="utf-8")
    assert "../api/#geometry-axis" in cheat


def test_s8_geometry_reference(tmp_path: Path) -> None:
    step = ROOT / "step0008"
    if not step.is_dir():
        pytest.skip("S8 not present")
    generate(step, tmp_path)
    data = json.loads((tmp_path / "modeling.json").read_text(encoding="utf-8"))
    assert (step / "api/modeling/geometry/anchor.yml").is_file()
    anchor = next(item for item in data["geometry_types"] if item["name"] == "Anchor")
    names = {member["name"] for member in anchor["values"]}
    assert {"CENTER", "BOTTOM", "FRONT_BOTTOM_LEFT", "TOP_RIGHT"} <= names
    _modeling_pages(tmp_path, data)
    api = tmp_path / "api"
    assert (api / "geometry/anchor/index.md").is_file()
    transformations = (api / "transformations/_index.md").read_text(encoding="utf-8")
    assert "[Anchor](../geometry/#geometry-anchor)" in transformations
    assert "shape.at(x=0, y=0, z=0, *, anchor=None)" in transformations


def test_rotation_overload_contract_and_pages(tmp_path: Path) -> None:
    step = ROOT / "step0022"
    if not step.is_dir():
        pytest.skip("S22 not present")
    generate(step, tmp_path)
    data = json.loads((tmp_path / "modeling.json").read_text(encoding="utf-8"))
    rotate = next(
        op for op in data["operations"] if op["id"] == "transformations.rotate"
    )
    signatures = ["shape.rotate(axis, angle)", "shape.rotate(*, x=0, y=0, z=0)"]
    assert rotate["syntax"].splitlines() == signatures
    _modeling_pages(tmp_path, data)
    overview = (tmp_path / "api/shape/_index.md").read_text(encoding="utf-8")
    assert " / ".join(signatures) in overview
    operations = load_contract(step)
    rotate = next(op for op in operations if op["id"] == "transformations.rotate")
    rotate["overloads"][1][0]["default"] = 10
    package = griffe.load(
        "forge",
        search_paths=[step / "src"],
        allow_inspection=False,
        resolve_aliases=True,
    )
    with pytest.raises(ValueError, match="Parameter contract mismatch"):
        validate_bindings(step, package, operations)


def test_s44_named_geometry_category(tmp_path: Path) -> None:
    step = ROOT / "step0044"
    if not step.is_dir():
        pytest.skip("S44 not present")
    generate(step, tmp_path)
    data = json.loads((tmp_path / "modeling.json").read_text(encoding="utf-8"))
    _modeling_pages(tmp_path, data)
    api = tmp_path / "api"
    overview = (api / "shape2d/_index.md").read_text(encoding="utf-8")
    named = (api / "shape2d/named-geometry/_index.md").read_text(encoding="utf-8")
    primitives = (api / "primitives2d/_index.md").read_text(encoding="utf-8")
    index = (api / "_index.md").read_text(encoding="utf-8")
    assert "[Named Geometry](named-geometry/)" in overview
    assert "[primitives](../primitives2d/)" in overview
    assert "profile.segments" in named
    assert "profile.vertices" in named
    assert "profile.segment_names()" not in named
    assert "profile.vertex_names()" not in named
    assert "RoundedRectangle2D(" in primitives
    assert "profile.segments" not in primitives
    assert index.count("](shape2d/)") == 1

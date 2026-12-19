import json
from pathlib import Path

import griffe
import pytest
import yaml

from forge_dev_tools.documentation import generate
from forge_dev_tools.layout import step_name
from forge_dev_tools.modeling_api import _load_yaml, load_contract, validate_bindings
from forge_dev_tools.modeling_render import render_cheatsheet, render_reference
from forge_dev_tools.pages.content.api_pages import write_modeling_pages
from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.content.site_data import write_modeling_data
from forge_dev_tools.pages.git_source import GitSource

ROOT = Path(__file__).resolve().parents[3]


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
    write_modeling_pages(tmp_path, data)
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
    write_modeling_pages(tmp_path, data)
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
    write_modeling_pages(tmp_path, data)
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
    write_modeling_pages(tmp_path, data)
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
    write_modeling_pages(tmp_path, data)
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


def test_material_features_have_dedicated_current_reader_categories(
    tmp_path: Path,
) -> None:
    """Keep authored IDs, historical categories and legacy deep links intact."""
    sheet = (
        "sheet-metal",
        "contour-flange",
        "flange",
        "fold",
        "hem",
        "path-flange",
        "perforate",
    )
    plastic = ("boss", "lip", "rest", "snap-fit", "plastic-at", "plastic-on")
    ordinary = ("extrude", "shell", "fillet", "shape-rectangular-pattern")
    operations = [
        {
            "id": f"features.{name}",
            "name": name,
            "categories": [{"id": "features", "title": "Features", "order": 16}],
            "syntax": "shape.operation()",
            "description": f"Description of {name}.",
            "returns": "Shape",
            "return_description": "Result.",
            "parameters": [],
            "examples": [{"name": "Example", "code": "model = None"}],
            "support": {},
            "evidence": {},
        }
        for name in (*sheet, *plastic, *ordinary)
    ]
    data = {"operations": operations, "step": "step0113"}
    before = json.dumps(data)
    write_modeling_pages(tmp_path / "current", data, compact_reference=True)
    write_modeling_pages(tmp_path / "history", data)
    assert json.dumps(data) == before
    api = tmp_path / "current/api"
    root = (api / "_index.md").read_text()
    legacy = (api / "features/_index.md").read_text()
    cheat = (tmp_path / "current/cheatsheet/index.md").read_text()
    for title, category, names in (
        ("Sheet Metal", "sheet-metal", sheet),
        ("Plastic", "plastic", plastic),
    ):
        detail = (api / category / "_index.md").read_text()
        assert f"[{title}]({category}/)" in root
        for name in names:
            anchor = f"features-{name}"
            assert f"{{#{anchor}}}" in detail
            assert f"Description of {name}." not in legacy
            assert f'forge-anchor "{anchor}"' in legacy
            assert f"../{category}/#{anchor}" in legacy
            assert f"{category}/#{anchor}" in root
            assert f"../api/{category}/#{anchor}" in cheat
        for name in ordinary:
            assert f"{{#features-{name}}}" not in detail
    for name in ordinary:
        assert f"{{#features-{name}}}" in legacy
    history = tmp_path / "history/api"
    assert not (history / "plastic").exists()
    assert not (history / "sheet-metal").exists()
    historical = (history / "features/_index.md").read_text()
    assert all(f"{{#features-{name}}}" in historical for name in (*sheet, *plastic))
    write_modeling_data(tmp_path, "dev", {**data, "specifications": {"schema": 1}})
    staged = json.loads((tmp_path / "forge/modeling/dev.json").read_text())
    assert staged["operations"] == operations
    assert staged["api_reader_categories"] == {
        **{f"features.{name}": "sheet-metal" for name in sheet},
        **{f"features.{name}": "plastic" for name in plastic},
    }


def test_current_reader_distinguishes_creators_and_receivers(
    tmp_path: Path, monkeypatch
) -> None:
    """Use actual canonical records and bindings; keep historical labels and IDs."""
    operations = load_contract(ROOT)
    bindings = _load_yaml(ROOT / "api/api-bindings.yml")["operations"]
    inventory = ROOT / "tests/integration/fixtures/modeling-operation-ids.txt"
    assert [op["id"] for op in operations] == inventory.read_text().splitlines()
    for op in operations:
        op["implementation"] = [
            {"symbol": symbol} for symbol in bindings[op["id"]]["symbols"]
        ]
        op["support"] = {}
        op["evidence"] = {}
    data = {"operations": operations, "step": step_name(ROOT)}
    before = json.dumps(data)
    write_modeling_pages(tmp_path / "current", data, compact_reference=True)
    write_modeling_pages(tmp_path / "history", data)

    # Exercise the actual shared TEST step path, not the source-only preview.
    reader = GitSource(tmp_path)
    source, build = "a" * 40, "b" * 40
    step = data["step"]
    manifest = f"{step}/manifest.json"
    monkeypatch.setattr(reader, "revision", lambda ref: ref)
    monkeypatch.setattr(reader, "files", lambda ref: [])
    monkeypatch.setattr(
        reader,
        "read",
        lambda ref, path: json.dumps({"source_sha": source, "result": "passed"}),
    )
    generator = SiteGenerator(reader, "owner/repo")
    monkeypatch.setattr(generator._modeling, "read", lambda *args, **kwargs: data)
    generator._step(
        step, source, build, set(), {manifest}, tmp_path / "test", candidate=True
    )
    candidate = tmp_path / "test/steps" / step
    current = tmp_path / "current"
    for folder in ("api", "cheatsheet"):
        expected = {
            path.relative_to(current): path.read_text()
            for path in (current / folder).rglob("*.md")
        }
        actual = {
            path.relative_to(candidate): path.read_text()
            for path in (candidate / folder).rglob("*.md")
        }
        assert actual == expected
    assert json.dumps(data) == before

    api = tmp_path / "current/api"
    root = (api / "_index.md").read_text()
    cheat = (tmp_path / "current/cheatsheet/index.md").read_text()
    primitive = (api / "primitives3d/_index.md").read_text()
    planar_primitives = (api / "primitives2d/_index.md").read_text()
    path_elements = (api / "path-elements/_index.md").read_text()
    positioning = (api / "transformations/_index.md").read_text()
    components = (api / "components/_index.md").read_text()
    drawings = (api / "drawings/_index.md").read_text()
    materials = (api / "materials/_index.md").read_text()
    solid = (api / "shape3d/_index.md").read_text()
    assert not (api / "body").exists()
    assert not (api / "shape").exists()
    planar = (api / "shape2d/_index.md").read_text()
    named = (api / "shape2d/named-geometry/_index.md").read_text()
    assert 'title: "Shape2D"' in planar
    assert "### Operations {#shape2d--named-geometry}" in named
    assert "### Named Geometry {#shape2d--named-geometry}" in planar
    assert "### Shape2D / Named Geometry" not in named
    assert "### Shape2D / Named Geometry" not in planar
    assert "Shape 2D" not in planar
    assert "Shape 2D" not in named
    historical_planar = (tmp_path / "history/api/shape2d/_index.md").read_text()
    assert 'title: "Shape 2D"' in historical_planar
    assert "[Component](components/)" in root
    assert "[Components](components/)" not in root
    assert "[Drawing](drawings/)" in root
    assert "[Material](materials/)" in root
    assert "[Path elements](path-elements/)" in root
    assert "[Path2D](../primitives2d/#primitives2d-path)" in path_elements
    assert "[Path elements](../path-elements/)" in planar_primitives
    assert "{#primitives2d-path}" in planar_primitives
    assert "{#primitives2d-path}" not in path_elements
    assert "[Down](path-elements/#primitives2d-down) — Path element" in root
    assert "[Down](../api/path-elements/#primitives2d-down) | Path element |" in cheat
    assert "**Path element** —" in path_elements
    historical_primitives = (
        tmp_path / "history/api/primitives2d/_index.md"
    ).read_text()
    assert not (tmp_path / "history/api/path-elements").exists()
    for name in (
        "start",
        "line-to",
        "line-by",
        "arc-to",
        "arc-by",
        "right",
        "left",
        "up",
        "down",
        "close",
    ):
        anchor = f"primitives2d-{name}"
        assert f"{{#{anchor}}}" in path_elements
        assert f"{{#{anchor}}}" not in planar_primitives
        assert f'forge-anchor "{anchor}"' in planar_primitives
        assert f"../path-elements/#{anchor}" in planar_primitives
        assert f"path-elements/#{anchor}" in root
        assert f"../api/path-elements/#{anchor}" in cheat
        assert f"{{#{anchor}}}" in historical_primitives
    assert "### Standalone calls {#component--standalone-calls}" in components
    assert "### Standalone calls {#drawing--standalone-calls}" in drawings
    assert "### Methods and operators {#drawing--methods-and-operators}" in drawings
    assert "### Operations {#path-elements}" in path_elements
    assert "### Path elements\n" not in path_elements
    assert "### Drawing — Standalone calls" in root
    assert "## Drawing — Standalone calls" in cheat
    assert root.index("### Create geometry") < root.index(
        "### Work with existing geometry"
    )
    assert root.index("[Primitives 3D](primitives3d/)") < root.index(
        "[Shape3D](shape3d/)"
    )
    assert "[Box](primitives3d/#primitives3d-box) — Constructor" in root
    assert "[Shape3D.on](transformations/#transformations-on) — Method" in root
    assert "[Component.on](components/#components-on-component) — Method" in root
    assert "[Occurrence.on](components/#components-on-occurrence) — Method" in root
    assert root.count("{{< forge-api-categories >}}") == 1
    assert root.count("{{< /forge-api-categories >}}") == 1
    assert root.count("{{< forge-api-category >}}") == 5
    assert root.count("{{< /forge-api-category >}}") == 5
    assert "[Complete operation index](#modeling-api)" in root
    assert "[Cheatsheet](../cheatsheet/)" in root
    assert "[Shape3D operations](../shape3d/)" in primitive
    assert '{{< forge-details "Complete examples" >}}' in primitive
    assert '{{< forge-details "Support and verification" >}}' in primitive
    assert "{{< /forge-details >}}" in primitive
    assert (
        "forge-details"
        not in (tmp_path / "history/api/primitives3d/_index.md").read_text()
    )
    assert "#### Box {#primitives3d-box}" in primitive
    assert "**Constructor** —" in primitive
    assert '{{< forge-anchor "forge-api-reference-marker" "" >}}' in primitive
    assert '{{< forge-anchor "forge-api-cheatsheet-marker" "" >}}' in cheat
    assert primitive.index(
        "### Standalone calls {#primitives-3d--standalone-calls}"
    ) < primitive.index(
        "### Methods and operators {#primitives-3d--methods-and-operators}"
    )
    assert "### Primitives 3D —" not in primitive
    assert "### Primitives 3D — Standalone calls" in root
    assert "## Primitives 3D — Standalone calls" in cheat
    historical_primitive = (tmp_path / "history/api/primitives3d/_index.md").read_text()
    assert "## Primitives 3D\n" in historical_primitive
    assert primitive.index("#### Tube {#primitives3d-tube}") < primitive.index(
        "#### Hole.on {#primitives3d-hole-on}"
    )
    assert (
        "[Shape3D.on](../api/transformations/#transformations-on) | Method |" in cheat
    )
    assert "[Box](../api/primitives3d/#primitives3d-box) | Constructor |" in cheat

    on = positioning.split("#### Shape3D.on {#transformations-on}", 1)[1]
    on = on.split("\n#### ", 1)[0]
    assert on.index("**Usage**") < on.index("**Syntax**")
    assert on.count("Place the local bottom on a target datum.") == 1
    assert on.index("**Returns:**") < on.index("**Behavior and limitations**")
    assert "Origin and center targets are unsupported." in on
    assert "without an implicit Boolean" in on
    assert "#### Component.attach {#components-attach-component}" in components
    assert "#### Occurrence.attach {#components-attach-occurrence}" in components
    assert "persistent revolute joint" in components
    assert "**Centered on the top face**" in on
    assert "**on center**" not in on

    # The previously missing drawing/presentation reader entries must
    # expose short usage before syntax, with the full contract still present.
    for name in (
        "drawing-dimension",
        "drawing-faces",
        "drawing-linear",
        "drawing-note",
        "drawing-radial",
        "drawing-revision",
        "drawing-view",
        "with-drawing",
        "with-exploded-view",
        "show-exploded",
        "show-assembled",
    ):
        if name.startswith("drawing-") or name == "with-drawing":
            anchor = f"components-{name}"
            assert f'forge-anchor "{anchor}"' in components
            assert f"../drawings/#{anchor}" in components
            assert f"drawings/#{anchor}" in root
            assert f"../api/drawings/#{anchor}" in cheat
            assert f"{{#{anchor}}}" not in components
            page = drawings
        else:
            page = components
        entry = page.split(f"{{#components-{name}}}", 1)[1]
        entry = entry.split("\n#### ", 1)[0]
        assert entry.index(" — ") < entry.index("**Usage**")
        assert entry.index("**Usage**") < entry.index("**Syntax**")
        assert entry.index("**Behavior and limitations**") < entry.index(
            '{{< forge-details "Complete examples" >}}'
        )

    for origin, name, legacy in (
        ("components", "material", components),
        ("components", "with-material", components),
        ("shape3d", "with-material", solid),
    ):
        anchor = f"{origin}-{name}"
        assert f"{{#{anchor}}}" in materials
        assert f"{{#{anchor}}}" not in legacy
        assert f'forge-anchor "{anchor}"' in legacy
        assert f"../materials/#{anchor}" in legacy
        assert f"materials/#{anchor}" in root
        assert f"../api/materials/#{anchor}" in cheat
    assert "#### Component.with_drawing {#components-with-drawing}" in drawings
    assert "#### DrawingDimension.linear {#components-drawing-linear}" in drawings
    assert not (tmp_path / "history/api/drawings").exists()
    assert not (tmp_path / "history/api/materials").exists()
    historical_components = (tmp_path / "history/api/components/_index.md").read_text()
    assert "{{< forge-anchor" not in historical_components
    assert "{#components-drawing-dimension}" in historical_components
    assert (
        "[Components](components/)" in (tmp_path / "history/api/_index.md").read_text()
    )

    history = (tmp_path / "history/api/transformations/_index.md").read_text()
    assert "### on {#transformations-on}" in history
    assert "#### Shape.on" not in history
    assert "**Complete examples**" in history
    assert "forge-details" not in history
    assert "**Behavior and limitations**" not in history
    assert "forge-api-reference-marker" not in history
    for op in operations:
        anchor = op["id"].replace(".", "-")
        assert root.count(f'forge-anchor "{anchor}"') == 1
        assert f"/#{anchor})" in cheat


@pytest.mark.parametrize(
    "qualification",
    [
        "Source-only candidate preview; no executed test evidence.",
        "Candidate qualification: failed; not an accepted release.",
        "passed",
    ],
)
def test_current_api_provenance_does_not_claim_qualified_source(
    tmp_path, qualification
):
    data = {
        "step": "step0136",
        "source_sha": "a" * 40,
        "qualification": qualification,
        "operations": [],
    }
    for text in (
        render_reference(data, reader=True),
        render_cheatsheet(data, compact_destinations={}),
    ):
        assert "Step: **step0136**" in text
        assert f"Source revision: `{data['source_sha']}`" in text
        assert f"Qualification: **{qualification}**" in text
        assert "Qualified source:" not in text
        assert "Snapshot:" not in text

    # The compact index and geometry overview also use the shared renderer.
    data["geometry_types"] = [
        {
            "name": "Axis",
            "value_type": "enum",
            "description": "Cartesian direction.",
            "values": [{"name": "X", "value": "X"}],
            "members": [],
            "usage": [],
        }
    ]
    write_modeling_pages(tmp_path, data, compact_reference=True)
    geometry_type = (tmp_path / "api/geometry/axis/index.md").read_text()
    assert "forge-api-reference-marker" in geometry_type
    for route in ("api/_index.md", "api/geometry/_index.md", "cheatsheet/index.md"):
        text = (tmp_path / route).read_text()
        assert "Step: **step0136**" in text
        assert f"Source revision: `{data['source_sha']}`" in text
        assert f"Qualification: **{qualification}**" in text
        assert "Qualified source:" not in text

    # Retain the historical presentation; do not rewrite frozen output.
    for text in (render_reference(data), render_cheatsheet(data)):
        assert "Snapshot: **step0136**" in text
        assert f"Qualified source: `{data['source_sha']}`" in text

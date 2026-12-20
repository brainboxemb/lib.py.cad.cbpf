"""Verify file loading, diagnostics and scoped reusable-model imports."""

import sys
from pathlib import Path
from types import ModuleType

import pytest

from cbpf import ForgeError
from cbpf.forge import Forge
from cbpf.ir import BoxIR, ModelIR, Shape3DIR


def test_load_user_dimensions(tmp_path: Path) -> None:
    """Given: A file declaring a box with a calculated length.
    When: Load the file through Forge.
    Then: Return the neutral box geometry of 14 by 4 by 3 mm.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box\nmodel = Box(7 * 2, 4, 3)\n",
        encoding="utf-8",
    )
    assert Forge().load_file_model(script) == ModelIR((Shape3DIR(BoxIR(14, 4, 3)),))


@pytest.mark.parametrize(
    ("source", "code"),
    [
        ("other = 1", "MODEL_MISSING"),
        ("model = 1", "MODEL_INVALID_TYPE"),
        ("model = (", "MODEL_SYNTAX_ERROR"),
        ("from cbpf import Shell", "API_SYMBOL_UNAVAILABLE"),
        ("from cbpf import Model", "API_SYMBOL_UNAVAILABLE"),
        ("raise NameError('custom')", "MODEL_EXECUTION_ERROR"),
        ("import nonexistent_forge_test_dependency", "MODEL_EXECUTION_ERROR"),
        ("from cbpf import Box\nmodel = Box(0, 1, 2)", "INVALID_DIMENSION"),
    ],
)
def test_invalid_result(tmp_path: Path, source: str, code: str) -> None:
    """Given: Eight model sources with missing or invalid roots, imports or dimensions.
    When: Load each source from a file.
    Then: Report the expected error code and the actual source path.
    """
    script = tmp_path / "model.py"
    script.write_text(source, encoding="utf-8")
    with pytest.raises(ForgeError) as caught:
        Forge().load_file_model(script)
    assert caught.value.code == code
    assert caught.value.location is not None
    assert caught.value.location["path"] == str(script)


def test_missing_file(tmp_path: Path) -> None:
    """Given: A path to an absent model file.
    When: Load that file through Forge.
    Then: Report MODEL_FILE_NOT_FOUND with a FileNotFoundError cause.
    """
    with pytest.raises(ForgeError) as caught:
        Forge().load_file_model(tmp_path / "missing.py")
    assert caught.value.code == "MODEL_FILE_NOT_FOUND"
    assert isinstance(caught.value.__cause__, FileNotFoundError)


def test_shape_substitution(tmp_path: Path) -> None:
    """Given: A model defining a subclass of the public shape representation.
    When: Load the subclass instance from a file.
    Then: Return the specified 2 by 3 by 4 mm box at the origin.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf.frontend.shapes.shape3d import Shape3D\n"
        "from cbpf.ir.shape import Shape3DIR\n"
        "from cbpf.ir import BoxIR\n"
        "class Other(Shape3D):\n"
        "    pass\n"
        "model = Other(Shape3DIR(BoxIR(2, 3, 4)))\n",
        encoding="utf-8",
    )
    assert Forge().load_file_model(script).to_dict() == {
        "type": "model",
        "objects": [
            {
                "geometry": {"type": "box", "length": 2, "width": 3, "height": 4},
                "position": [0, 0, 0],
            }
        ],
    }


def test_loader_preserves_helpers_and_python_control_flow(tmp_path: Path):
    """Given: A script using a local helper, a loop and an editable width.
    When: Load and evaluate the model.
    Then: Return the specified 62 by 4 by 3 mm box.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box, num\n"
        "width_mm = 60\n"
        "hole_count = 3\n"
        "def helper(value):\n"
        "    local = 2\n"
        "    return value + local\n"
        "for i in range(num(hole_count)):\n"
        "    pass\n"
        "model = Box(num(helper(width_mm)), 4, 3)\n",
        encoding="utf-8",
    )
    assert Forge().load_file_model(script) == ModelIR((Shape3DIR(BoxIR(62, 4, 3)),))


@pytest.mark.parametrize(
    "change",
    ["width_mm = 30", "width_mm += 2", "for width_mm in range(2):\n    pass"],
)
def test_loader_rejects_parameter_reassignment(tmp_path: Path, change: str):
    """Given: An editable width followed by one of three assignments.
    When: Load each modified script.
    Then: Reject reassignment and report line 3.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box\nwidth_mm = 60\n" + change + "\nmodel = Box(1, 2, 3)\n",
        encoding="utf-8",
    )
    with pytest.raises(ForgeError) as caught:
        Forge().load_file_model(script)
    assert caught.value.code == "PARAMETER_REASSIGNMENT"
    assert caught.value.location["line"] == 3


def test_num_diagnostics_and_dependency(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
):
    """Given: Two editable dimensions used through symbolic and numeric access.
    When: Load the box and capture diagnostic messages.
    Then: Publish only width_mm and report partial and absent dependencies.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box, num\n"
        "width_mm = 60\n"
        "depth_mm = 40\n"
        "_snapshot = num(width_mm)\n"
        "Box(width_mm, num(depth_mm), 10)\n",
        encoding="utf-8",
    )
    model = Forge().load_file_model(script)
    assert [item.name for item in model.parameters] == ["width_mm"]
    assert "width_mm also read via num(); partial dependency" in caplog.text
    assert "depth_mm read via num(); no native dependency" in caplog.text


def test_import_paths_nested_catalog(tmp_path, monkeypatch):
    """Given: Flat reusable files in the actual catalog's nested cbpf layout.
    When: Configure explicit, single-level and recursive patterns and load
    a module-qualified component through the ordinary Python import.
    Then: The exact component parameters and dependent helper are available.
    """
    panel = tmp_path / "models/components/hub75_panel/cbpf"
    materials = tmp_path / "models/assemblies/hub75_wood_frame/cbpf"
    nested = tmp_path / "models/components/hub75_panel/detailed/cbpf"
    for folder in (panel, materials, nested):
        folder.mkdir(parents=True)
    (panel / "HubPanel.py").write_text(
        "from cbpf import Box, component\n"
        "import HubMaterials\n"
        "@component\n"
        "class Hub75Panel:\n"
        "    length_mm = 160\n"
        "    def build(self):\n"
        "        return Box(self.length_mm, HubMaterials.WIDTH, 3)\n",
        encoding="utf-8",
    )
    (materials / "HubMaterials.py").write_text("WIDTH = 40\n", encoding="utf-8")
    (nested / "HubDetail.py").write_text("HEIGHT = 3\n", encoding="utf-8")
    source = (
        "import HubPanel\n"
        "import HubDetail\n"
        "assert HubDetail.HEIGHT == 3\n"
        "model = HubPanel.Hub75Panel(length_mm=170)\n"
    )
    script = tmp_path / "model.py"
    script.write_text(source, encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    forge = Forge()
    forge.set_import_paths(["models/components/*/cbpf", "models/**/cbpf", panel])
    assert forge.get_import_paths() == (panel, materials, nested)
    old_path = sys.path[:]
    old_bytecode = sys.dont_write_bytecode
    model = forge.load_model(source)
    assert {p.name: p.evaluate() for p in model.parameters} == {"length_mm": 170}
    assert forge.load_file_model(script).to_dict() == model.to_dict()
    assert sys.path == old_path
    assert sys.dont_write_bytecode == old_bytecode
    assert "HubPanel" not in sys.modules
    assert "HubMaterials" not in sys.modules
    assert "HubDetail" not in sys.modules
    assert not list(tmp_path.rglob("__pycache__"))


def test_import_paths_isolate_same_module_name(tmp_path, monkeypatch):
    """Given: Two projects and a pre-existing module of the same name.
    When: Load models in both projects and change lookup precedence.
    Then: Each load uses its own source and restores the caller's cache.
    """
    first = tmp_path / "first"
    second = tmp_path / "second"
    for directory, width in ((first, 12), (second, 24)):
        directory.mkdir()
        (directory / "SharedPart.py").write_text(f"WIDTH = {width}\n", encoding="utf-8")
    original = ModuleType("SharedPart")
    original.WIDTH = 99
    monkeypatch.setitem(sys.modules, "SharedPart", original)
    source = (
        "import SharedPart\nfrom cbpf import Box\nmodel = Box(SharedPart.WIDTH, 4, 3)\n"
    )
    a, b = Forge(), Forge()
    a.set_import_paths([first, second])
    b.set_import_paths([second, first])
    for forge, width in ((a, 12), (b, 24), (a, 12)):
        assert forge.load_model(source) == ModelIR((Shape3DIR(BoxIR(width, 4, 3)),))
        assert sys.modules["SharedPart"] is original
    (first / "SharedPart.py").write_text("WIDTH = 36\n", encoding="utf-8")
    assert a.load_model(source) == ModelIR((Shape3DIR(BoxIR(36, 4, 3)),))
    a.set_import_paths([])
    assert a.get_import_paths() == ()
    assert a.load_model(source) == ModelIR((Shape3DIR(BoxIR(99, 4, 3)),))


def test_import_paths_cleanup_on_model_failure(tmp_path, monkeypatch):
    """Given: A configured module and pre-existing same-name caller module.
    When: A model imports it and raises an exception.
    Then: Restore both the search path and caller module identity.
    """
    (tmp_path / "BrokenPart.py").write_text("VALUE = 1\n", encoding="utf-8")
    original = ModuleType("BrokenPart")
    monkeypatch.setitem(sys.modules, "BrokenPart", original)
    old_path = sys.path[:]
    old_bytecode = sys.dont_write_bytecode
    forge = Forge()
    forge.set_import_paths([tmp_path])
    with pytest.raises(ForgeError, match="deliberate"):
        forge.load_model(
            "import BrokenPart\nassert BrokenPart.VALUE == 1\n"
            "raise RuntimeError('deliberate')"
        )
    assert sys.modules["BrokenPart"] is original
    assert sys.path == old_path
    assert sys.dont_write_bytecode == old_bytecode


def test_import_paths_validation_is_atomic(tmp_path):
    """Given: One valid configured directory.
    When: An unmatched glob or file is configured instead.
    Then: Reject with a structured error without losing the previous paths.
    """
    forge = Forge()
    literal = tmp_path / "library[1]"
    literal.mkdir()
    forge.set_import_paths([literal])
    file = tmp_path / "part.py"
    file.touch()
    for bad in ([tmp_path / "missing"], [tmp_path / "*.py"], [file], "bad"):
        with pytest.raises(ForgeError) as caught:
            forge.set_import_paths(bad)
        assert caught.value.code == "INVALID_IMPORT_PATH"
        assert forge.get_import_paths() == (literal,)


def test_import_paths_refuse_core_module_shadowing(tmp_path):
    """Given: A configured flat file named cbpf.py.
    When: Load trusted model source.
    Then: Reject before replacing the library's own module.
    """
    (tmp_path / "cbpf.py").touch()
    forge = Forge()
    forge.set_import_paths([tmp_path])
    original = sys.modules["cbpf"]
    with pytest.raises(ForgeError, match="Reserved Python module name"):
        forge.load_model("from cbpf import Box\nmodel = Box(1, 2, 3)")
    assert sys.modules["cbpf"] is original


def test_model_authoring_csg_root_does_not_require_model_variable():
    """Given: A CSG script with no explicit model variable.
    When: Load the source through Forge.
    Then: Discover one final named body and its three authored parameters.
    """
    model = Forge().load_model(
        """
from cbpf import Axis, Box, Cylinder, Sphere

size_mm = 50
sphere_radius_mm = size_mm / 1.5
bore_radius_mm = size_mm / 3

body = Sphere(r=sphere_radius_mm, name="CsgCube") & Box(
    size_mm, size_mm, size_mm
)
hole_x = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.X)
hole_y = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Y)
hole_z = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Z)
body = body - (hole_x + hole_y + hole_z)
"""
    )
    (root,) = model.objects
    assert root.name == "CsgCube"
    assert root.geometry.operation == "cut"
    assert [parameter.name for parameter in model.parameters] == ["size_mm"]

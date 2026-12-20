"""Source-only collaboration without a native runtime."""

import json
import subprocess
import sys

from cbpf import RectTube


def test_rect_tube_constructs_ir():
    """Verify the public helper returns shell intent without CAD.

    Given: Literal rectangular tube dimensions.
    When: The frontend creates neutral IR.
    Then: The top-level geometry is a ShellIR.
    """
    from cbpf.ir import ShellIR

    assert isinstance(RectTube(80, 50, 2, 30).to_ir().geometry, ShellIR)


def test_cli_import_path_patterns(tmp_path):
    """Given: Two nested source directories with ordinary flat modules.
    When: Invoke the existing source-only CLI with two import patterns.
    Then: Resolve both modules and emit the expected neutral geometry.
    """
    for category, module, value in (
        ("components", "HubPanel", 160),
        ("assemblies", "HubMaterials", 40),
    ):
        directory = tmp_path / "models" / category / "library" / "cbpf"
        directory.mkdir(parents=True)
        (directory / f"{module}.py").write_text(f"SIZE = {value}\n", encoding="utf-8")
    (tmp_path / "model.py").write_text(
        "from cbpf import Box\nimport HubPanel\nimport HubMaterials\n"
        "model = Box(HubPanel.SIZE, HubMaterials.SIZE, 3)\n",
        encoding="utf-8",
    )
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "cbpf",
            "model.py",
            "--import-path",
            "models/components/*/cbpf",
            "--import-path",
            "models/assemblies/**/cbpf",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert json.loads(result.stdout)["objects"][0]["geometry"] == {
        "type": "box",
        "length": 160,
        "width": 40,
        "height": 3,
    }


def test_common_body_identity_in_fresh_process() -> None:
    """Given: The normal public modeling import in a new Python process.
    When: Construct and combine two primitive bodies.
    Then: Shape3D is the same class in both imports; the result retains its operands.
    """
    script = """
from cbpf import *
from cbpf.frontend.shapes.shape import Shape
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.frontend.primitives3d import Shape3D as PrimitiveExport

body = Box(20, 20, 10)
tool = Cylinder(d=4, h=20)
result = body - tool
assert Shape3D is PrimitiveExport
assert isinstance(body, Shape3D)
assert isinstance(body, Shape)
assert type(result) is Shape3D
assert result.to_ir().geometry.left is body.to_ir()
assert result.to_ir().geometry.right is tool.to_ir()
"""
    subprocess.run([sys.executable, "-c", script], check=True)

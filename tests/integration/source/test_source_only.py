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

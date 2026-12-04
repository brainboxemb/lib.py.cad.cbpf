"""File and memory inputs must share the same compiler and model semantics."""

import json
from pathlib import Path

import pytest

from forge.forge import Forge
from forge.model_compiler import compile_model_source
from forge.shared.diagnostics import ForgeError

EXAMPLES = Path(__file__).resolve().parents[2] / "examples"


@pytest.mark.parametrize(
    "name",
    [
        "absolute_box",
        "cone",
        "torus",
        "parameter_box",
        "sketch_plate",
        "extrude_cut",
        "parameter_plate",
        "component_context",
        "parameter_plate_function",
        "component_parameter_model",
        "component_constructor_model",
        "shape_pattern_feature",
        "fillet_vertical",
        "chamfer_vertical",
        "chamfer_asymmetric",
    ],
)
def test_file_and_memory_sources_match(name: str):
    source = EXAMPLES / name / "model.py"
    expected = json.loads((source.parent / "expected-ir.yml").read_text())
    assert Forge().load_file_model(source).to_dict() == expected
    actual = Forge().load_model(source.read_bytes(), filename=f"<memory:{name}>")
    assert actual.to_dict() == expected


def test_logical_source_name_and_encoding():
    data = (
        b"# coding: latin-1\n"
        b"from forge import Box\n"
        b"assert __file__ == '<memory:model>'\n"
        b"model = Box(1, 2, 3, name='caf\xe9')\n"
    )
    model = compile_model_source(data, "<memory:model>")
    assert model.objects[0].to_dict()["name"] == "caf\xe9"


def test_memory_parameter_diagnostic_preserves_source_name():
    data = (
        b"from forge import Box\n"
        b"width_mm = 60\n"
        b"width_mm = 40\n"
        b"model = Box(width_mm, 40, 10)\n"
    )
    with pytest.raises(ForgeError) as caught:
        compile_model_source(data, "<memory:model>")
    assert caught.value.code == "PARAMETER_REASSIGNMENT"
    assert caught.value.location == {"path": "<memory:model>", "line": 3}


def test_memory_warnings_use_injected_logger(caplog: pytest.LogCaptureFixture):
    import logging

    data = b"from forge import Box\nunused_mm = 7\nmodel = Box(1, 2, 3)\n"
    compile_model_source(data, "<memory:model>", logger=logging.getLogger(__name__))
    assert "Unused parameter unused_mm" in caplog.text


@pytest.mark.parametrize(
    "data, code, line",
    [
        (b"from forge import Box\nmodel = Box(\n", "MODEL_SYNTAX_ERROR", 2),
        (b"from forge import MissingSymbol\n", "API_SYMBOL_UNAVAILABLE", 1),
        (b"raise RuntimeError('failed')\n", "MODEL_EXECUTION_ERROR", 1),
        (b"from forge import Box\nmodel = Box(0, 2, 3)\n", "INVALID_DIMENSION", 2),
    ],
)
def test_memory_errors_have_logical_location(data, code, line):
    with pytest.raises(ForgeError) as caught:
        compile_model_source(data, "document://test/model.py")
    assert caught.value.code == code
    assert caught.value.location["path"] == "document://test/model.py"
    assert caught.value.location["line"] == line


def test_memory_compile_needs_no_application_io(monkeypatch):
    import builtins
    import os
    import subprocess

    def forbidden(*args, **kwargs):
        raise AssertionError("Compilation attempted application I/O.")

    # Imports are already resolved; trusted self-contained model compilation
    # itself must not open paths or spawn a process.
    monkeypatch.setattr(builtins, "open", forbidden)
    monkeypatch.setattr(os, "open", forbidden)
    monkeypatch.setattr(Path, "read_bytes", forbidden)
    monkeypatch.setattr(subprocess, "Popen", forbidden)
    result = compile_model_source(
        b"from forge import Box\nmodel = Box(1, 2, 3)\n",
        "document://test/model.py",
    )
    assert result.objects[0].to_dict()["geometry"]["length"] == 1


def test_minimal_warning_sink():
    class Sink:
        def __init__(self):
            self.messages = []

        def warning(self, message, *args):
            self.messages.append(message % args)

    sink = Sink()
    compile_model_source(
        b"from forge import Box\nunused_mm = 7\nmodel = Box(1, 2, 3)\n",
        "document://test/model.py",
        logger=sink,
    )
    assert sink.messages == ["Unused parameter unused_mm; not published."]


def test_public_source_loader_text_and_bytes():
    source = "from forge import Box\nmodel = Box(1, 2, 3)\n"
    forge = Forge()
    assert (
        forge.load_model(source).to_dict()
        == forge.load_model(source.encode()).to_dict()
    )


def test_source_string_is_never_a_path(tmp_path):
    path = tmp_path / "model.py"
    path.write_text("from forge import Box\nmodel = Box(1, 2, 3)")
    forge = Forge()
    with pytest.raises(ForgeError):
        forge.load_model(str(path))
    with pytest.raises(ForgeError) as caught:
        forge.load_model(path)
    assert caught.value.code == "MODEL_INVALID_SOURCE"
    assert (
        forge.load_file_model(path).to_dict()
        == forge.load_model(path.read_text()).to_dict()
    )


def test_public_source_api_without_standalone_imports():
    import subprocess
    import sys

    script = """
import builtins
original_import = builtins.__import__
def restricted(name, *args, **kwargs):
    if name.split('.')[0] in ('logging', 'pathlib'):
        raise AssertionError('Standalone import: ' + name)
    return original_import(name, *args, **kwargs)
builtins.__import__ = restricted
from forge.forge import Forge
ir = Forge().load_model('from forge import Box\\nmodel = Box(1, 2, 3)')
assert ir.objects[0].to_dict()['geometry']['length'] == 1
"""
    subprocess.run([sys.executable, "-c", script], check=True)

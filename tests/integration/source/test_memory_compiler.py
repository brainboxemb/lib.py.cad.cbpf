"""File and memory inputs must share the same compiler and model semantics."""

import json
from pathlib import Path

import pytest

import cbpf.compilation.compiler as compiler
from cbpf.compilation.compiler import compile_model_source
from cbpf.forge import Forge
from cbpf.shared.diagnostics import ForgeError

EXAMPLES = Path(__file__).resolve().parents[3] / "examples"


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
        "occurrence_pattern",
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
    """Given: Example models and their checked-in expected IR.
    When: Load each model from disk and from its bytes.
    Then: Both results equal the independent expected IR.
    """
    source = EXAMPLES / name / "model.py"
    expected = json.loads((source.parent / "expected-ir.yml").read_text())
    assert Forge().load_file_model(source).to_dict() == expected
    actual = Forge().load_model(source.read_bytes(), filename=f"<memory:{name}>")
    assert actual.to_dict() == expected


def test_logical_source_name_and_encoding():
    """Given: Latin-1 source bytes with an explicit logical filename.
    When: Compile directly from the bytes.
    Then: Preserve the logical filename and decode the name café.
    """
    data = (
        b"# coding: latin-1\n"
        b"from cbpf import Box\n"
        b"assert __file__ == '<memory:model>'\n"
        b"model = Box(1, 2, 3, name='caf\xe9')\n"
    )
    model = compile_model_source(data, "<memory:model>")
    assert model.objects[0].to_dict()["name"] == "caf\xe9"


def test_memory_parameter_diagnostic_preserves_source_name():
    """Given: Memory source with a reassigned editable width on line 3.
    When: Compile it using a logical filename.
    Then: Report PARAMETER_REASSIGNMENT at that filename and line.
    """
    data = (
        b"from cbpf import Box\n"
        b"width_mm = 60\n"
        b"width_mm = 40\n"
        b"model = Box(width_mm, 40, 10)\n"
    )
    with pytest.raises(ForgeError) as caught:
        compile_model_source(data, "<memory:model>")
    assert caught.value.code == "PARAMETER_REASSIGNMENT"
    assert caught.value.location == {"path": "<memory:model>", "line": 3}


def test_memory_warnings_use_injected_logger(caplog: pytest.LogCaptureFixture):
    """Given: Memory source with an unused editable width and an injected logger.
    When: Compile the source and capture log messages.
    Then: Report the unused parameter through the logger.
    """
    import logging

    data = b"from cbpf import Box\nunused_mm = 7\nmodel = Box(1, 2, 3)\n"
    compile_model_source(data, "<memory:model>", logger=logging.getLogger(__name__))
    assert "Unused parameter unused_mm" in caplog.text


@pytest.mark.parametrize(
    "data, code, line",
    [
        (b"from cbpf import Box\nmodel = Box(\n", "MODEL_SYNTAX_ERROR", 2),
        (b"from cbpf import MissingSymbol\n", "API_SYMBOL_UNAVAILABLE", 1),
        (b"raise RuntimeError('failed')\n", "MODEL_EXECUTION_ERROR", 1),
        (b"from cbpf import Box\nmodel = Box(0, 2, 3)\n", "INVALID_DIMENSION", 2),
    ],
)
def test_memory_errors_have_logical_location(data, code, line):
    """Given: Four invalid memory sources and their expected error locations.
    When: Compile each with a document URI.
    Then: Report the expected diagnostic code, URI and line.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(data, "document://test/model.py")
    assert caught.value.code == code
    assert caught.value.location["path"] == "document://test/model.py"
    assert caught.value.location["line"] == line


def test_memory_compile_needs_no_application_io(monkeypatch):
    """Given: A self-contained model and guards against file and process access.
    When: Compile the model from bytes.
    Then: Return the expected box length without invoking application I/O.
    """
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
        b"from cbpf import Box\nmodel = Box(1, 2, 3)\n",
        "document://test/model.py",
    )
    assert result.objects[0].to_dict()["geometry"]["length"] == 1


def test_minimal_warning_sink():
    """Given: A minimal warning sink and a model with an unused parameter.
    When: Compile the model using that sink.
    Then: Record the single expected warning.
    """

    class Sink:
        def __init__(self):
            self.messages = []

        def warning(self, message, *args):
            self.messages.append(message % args)

    sink = Sink()
    compile_model_source(
        b"from cbpf import Box\nunused_mm = 7\nmodel = Box(1, 2, 3)\n",
        "document://test/model.py",
        logger=sink,
    )
    assert sink.messages == ["Unused parameter unused_mm; not published."]


def test_public_source_loader_text_and_bytes():
    """Given: Equivalent model source as text and bytes.
    When: Load both through the public Forge API.
    Then: Return identical neutral model representations.
    """
    source = "from cbpf import Box\nmodel = Box(1, 2, 3)\n"
    forge = Forge()
    assert (
        forge.load_model(source).to_dict()
        == forge.load_model(source.encode()).to_dict()
    )


def test_source_string_is_never_a_path(tmp_path):
    """Given: A model file and its path represented as text and as a Path.
    When: Pass both paths to the public source loader, then load actual source.
    Then: Reject path inputs and produce equal IR for valid file and text loads.
    """
    path = tmp_path / "model.py"
    path.write_text("from cbpf import Box\nmodel = Box(1, 2, 3)")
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
    """Given: A fresh Python process that disallows logging and pathlib imports.
    When: Load a box through the public source API.
    Then: The subprocess succeeds and checks the expected box length.
    """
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
from cbpf.forge import Forge
ir = Forge().load_model('from cbpf import Box\\nmodel = Box(1, 2, 3)')
assert ir.objects[0].to_dict()['geometry']['length'] == 1
"""
    subprocess.run([sys.executable, "-c", script], check=True)


def test_compiler_retains_exact_authored_objects_and_actions(monkeypatch):
    """Given: A sketch extrusion in a component with a linked occurrence.
    When: Compile the source and inspect the completed ModelIR.
    Then: Retain the exact geometry, operation sources and placement targets.
    """
    loaded = []
    load = compiler.load_source_bytes

    def capture(*args, **kwargs):
        result = load(*args, **kwargs)
        loaded.append(result)
        return result

    monkeypatch.setattr(compiler, "load_source_bytes", capture)
    source = """
from cbpf import Circle2D, Component, Sketch

with Component("Part") as part:
    with Sketch("Profile") as sketch:
        seed = Circle2D(d=2).move(x=3)
        grid = sketch.rectangular_pattern(seed, count=(2, 1), spacing=5)
    body = sketch.extrude(3)
part.move(x=4)
linked = part.copy(name="Linked")
linked.move(x=12)
"""
    model = compile_model_source(source, "<memory:identity>")
    namespace = loaded[0].namespace
    part = namespace["part"].to_ir()
    sketch = namespace["sketch"].to_ir()
    body = namespace["body"].to_ir()
    linked = namespace["linked"].to_ir()
    assert len(model.objects) == 4
    assert model.objects[0] is part
    assert model.objects[1].target is part
    assert model.objects[2] is linked
    assert model.objects[3].target is linked
    assert linked.source is part
    assert part.objects[0] is body
    assert body.geometry.source is sketch
    assert sketch.entities[0] is namespace["seed"].to_ir()
    operation = sketch.operations[namespace["grid"]._index]
    assert sketch.operation_source(operation) is sketch.entities[0]

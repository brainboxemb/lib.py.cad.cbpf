"""Native verification of shared and independent component parameter edits."""

import json
from dataclasses import asdict
from pathlib import Path

import pytest
from test_component_native import _tree
from test_parameters_native import _query, _runtime, _table

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge


def test_native_component_parameter_scope():
    output, command = _runtime("component_parameter_scope_probe")
    script = output / "model.py"
    script.write_text(
        "from cbpf import Box, Component, Parameter\n"
        "shared_mm = 60\n"
        "with Component('Left') as left:\n"
        "    Box(shared_mm, Parameter('left__depth_mm', 40), 10)\n"
        "left.at(x=-100)\n"
        "left.copy(name='Copy').at(x=0)\n"
        "with Component('Right') as right:\n"
        "    Box(shared_mm, Parameter('right__depth_mm', 30), 10)\n"
        "right.at(x=100)\n",
        encoding="utf-8",
    )
    forge = Forge()
    model = forge.load_file_model(script)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {"ir": model.to_dict()}
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            evidence["execution"] = asdict(result)
            left, right = result.created_components
            (copy,) = result.created_occurrences
            assert left.component != right.component
            assert copy.component == left.component
            assert copy.source == left.occurrence
            assert set(_table(backend)) == {
                "shared_mm",
                "left__depth_mm",
                "right__depth_mm",
            }
            _verify(forge, 60, 40, 30)
            evidence["before"] = _tree(backend)
            forge.save(design)
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design)})
            _verify(fresh, 60, 40, 30)
            changed = _query(
                reopened,
                "parameters.change",
                {"name": "shared_mm", "expression": 80},
            )
            assert changed["errors"] == []
            bodies = _verify(fresh, 80, 40, 30)
            evidence["shared_edit"] = [asdict(body) for body in bodies]
            changed = _query(
                reopened,
                "parameters.change",
                {"name": "left__depth_mm", "expression": 50},
            )
            assert changed["errors"] == []
            bodies = _verify(fresh, 80, 50, 30)
            evidence["local_edit"] = [asdict(body) for body in bodies]
            evidence["after"] = _tree(reopened)
            evidence["parameters"] = _table(reopened)
            fresh.save(output / "edited.sc")
        finally:
            (output / "scope-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify(forge, width, left_depth, right_depth):
    bodies = forge.measure()
    ordered = sorted(bodies, key=lambda body: body.minimum)
    assert len(bodies) == 3
    for body, x, depth in zip(
        ordered, (-100, 0, 100), (left_depth, left_depth, right_depth), strict=True
    ):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(width * depth * 10)
        assert body.minimum == pytest.approx((x - width / 2, -depth / 2, -5))
        assert body.maximum == pytest.approx((x + width / 2, depth / 2, 5))
    return bodies


@pytest.mark.parametrize(
    "case", ["component_parameter_model", "component_constructor_model"]
)
def test_native_component_class_root(case):
    output, command = _runtime(case)
    folder = Path(__file__).resolve().parents[2] / "examples" / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        before = forge.measure()
        assert len(before) == 1
        assert before[0].volume_mm3 == pytest.approx(80 * 40 * 10)
        assert set(_table(backend)) == {"width_mm", "depth_mm", "height_mm"}
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "width_mm", "expression": 100}
        )
        assert changed["errors"] == []
        (after,) = fresh.measure()
        assert after.closed
        assert after.volume_mm3 == pytest.approx(100 * 40 * 10)
        assert after.minimum == pytest.approx((-50, -20, -5))
        assert after.maximum == pytest.approx((50, 20, 5))
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "execution_id": result.execution_id,
                "result": "passed",
                "bodies": [asdict(body) for body in before],
                "edited": [asdict(after)],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))

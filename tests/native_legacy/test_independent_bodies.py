import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from cbpf import Box, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir import ModelIR
from forge_dev_tools.native_batch import native_command

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "x"),
    [("independent_bodies", 40), ("overlapping_bodies", 0)],
)
@pytest.mark.verifies("VER-SHAPE-INDEPENDENT", id="TEST-SHAPE-INDEPENDENT")
def test_independent_native_bodies(case, x) -> None:
    """Given: Two separate Boxes that may overlap.
    When: Evaluate, save and reopen the model.
    Then: Both solids retain their individual bounds, volumes and identities.
    """
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    output = evidence / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    command = native_command(output)
    forge = Forge()
    forge.configure_logging(output / "logs")
    ir = forge.load_file_model(STEP / "examples" / case / "model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    with forge:
        result = forge.execute(ir)
        bodies = sorted(forge.measure(), key=lambda body: body.volume_mm3)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    _check_log(forge, backend)
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _reopen(reopened, output / "model.sc")
        after = sorted(fresh.measure(), key=lambda body: body.volume_mm3)
    assert after == bodies
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    assert len(bodies) == 2
    assert {body.name for body in bodies} == set(result.created_bodies)
    assert all(body.closed for body in bodies)
    assert [body.volume_mm3 for body in bodies] == pytest.approx([3000, 24000])
    assert bodies[0].minimum == pytest.approx((x - 5, -5, -15))
    assert bodies[0].maximum == pytest.approx((x + 5, 5, 15))
    assert bodies[1].minimum == pytest.approx((-30, -20, -5))
    assert bodies[1].maximum == pytest.approx((30, 20, 5))
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {"result": "passed", "observed": [asdict(body) for body in bodies]},
            indent=2,
        )
    )


@pytest.mark.parametrize("case", ["empty_intersection"])
def test_native_boolean_cardinality(case) -> None:
    """Given: Two disjoint rectangular solids.
    When: Execute their intersection.
    Then: Retain the observed empty-result diagnostic or check an empty result.
    """
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    output = evidence / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    command = native_command(output)
    base = Box(60, 40, 10)
    shape = base & Box(10, 10, 20).move(x=100)
    expected = []
    ir = ModelIR((shape.to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_logging(output / "logs")
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            bodies = sorted(forge.measure(), key=lambda body: body.minimum)
            forge.save(output / "model.sc")
    except ForgeError as error:
        (output / "verification.json").write_text(
            json.dumps({"result": "not_qualified", "diagnostic": str(error)}, indent=2)
        )
        if (
            case == "empty_intersection"
            and error.code == "BACKEND_COMMAND_FAILED"
            and "the intersection is empty" in str(error)
        ):
            directory = forge.session_directory
            records = json.loads((directory / "diagnostics.json").read_text())
            assert records == [{**error.to_dict(), "severity": "ERROR"}]
            assert error.details["arguments"]["params"]["operation"] == "intersect"
            assert "the intersection is empty" in (directory / "forge.log").read_text()
            native = directory / "solidcraft"
            assert json.loads((native / "session.json").read_text()) == list(
                backend.trace
            )
            assert (native / "stderr.log").is_file()
            return
        raise
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    assert len(bodies) == len(expected)
    assert set(result.created_bodies) == {body.name for body in bodies}
    _check_log(forge, backend)
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _reopen(reopened, output / "model.sc")
        assert sorted(fresh.measure(), key=lambda body: body.minimum) == bodies
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {"result": "passed", "observed": [asdict(body) for body in bodies]},
            indent=2,
        )
    )


@pytest.mark.verifies("VER-SHAPE-SPLIT-CUT", id="TEST-SHAPE-SPLIT-CUT")
def test_split_cut(native_case) -> None:
    """Given: A centered 60 by 40 by 10 mm Box and a separating cutter.
    When: Subtract the centered 10 by 60 by 20 mm Box, save and reopen.
    Then: Two closed solids retain the exact bounds, volumes and identities.
    """
    output, command = native_case("split_cut")
    base = Box(60, 40, 10)
    shape = base - Box(10, 60, 20)
    expected = [
        ((-30, -20, -5), (-5, 20, 5)),
        ((5, -20, -5), (30, 20, 5)),
    ]
    ir = ModelIR((shape.to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_logging(output / "logs")
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            bodies = sorted(forge.measure(), key=lambda body: body.minimum)
            forge.save(output / "model.sc")
    except ForgeError as error:
        (output / "verification.json").write_text(
            json.dumps({"result": "not_qualified", "diagnostic": str(error)}, indent=2)
        )
        raise
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    assert len(bodies) == len(expected)
    assert set(result.created_bodies) == {body.name for body in bodies}
    for body, (minimum, maximum) in zip(bodies, expected, strict=True):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(10000)
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)
    _check_log(forge, backend)
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _reopen(reopened, output / "model.sc")
        assert sorted(fresh.measure(), key=lambda body: body.minimum) == bodies
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {"result": "passed", "observed": [asdict(body) for body in bodies]},
            indent=2,
        )
    )

def _reopen(backend, path):
    backend._require_session().call(
        "execute", {"command": "doc.open", "params": {"path": str(path.resolve())}}
    )


def _check_log(forge, backend):
    directory = forge.session_directory
    assert directory is not None
    assert json.loads((directory / "diagnostics.json").read_text()) == []
    log = (directory / "forge.log").read_text()
    assert "Execution completed:" in log and "Session closed" in log
    native = directory / "solidcraft"
    assert json.loads((native / "session.json").read_text()) == list(backend.trace)
    assert (native / "stderr.log").is_file()
    assert not json.loads((native / "backend.json").read_text())["simulated"]

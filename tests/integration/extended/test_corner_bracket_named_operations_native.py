"""Full public CornerBracket versus independently pinned production geometry."""

import hashlib
import json
from pathlib import Path
from shutil import copyfile

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from forge.forge import Forge


def test_corner_bracket_named_operations_production_parity(native_case, native_query):
    """Compare the exact public CornerBracket to pinned production geometry.

    Given: A public model and byte-verified independent production STEP.
    When: Forge builds it, compares the STEP, reopens and edits inside radius.
    Then: Bounds, modifier references, sixteen holes and deviation <= 0.05 mm
          agree; the persisted radius edit increases closed-body volume.
    """
    output, command = native_case("corner_bracket_named_operations")
    source = Path(__file__).parent / "fixtures" / "corner_bracket.py"
    reference = source.with_name("corner_bracket_reference.step")
    data = reference.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    assert blob == "cb81b2c38c4b41e1f157286b97285809602c8407"
    forge = Forge()
    model = forge.load_file_model(source)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            (candidate,) = forge.measure()
            assert candidate.closed
            assert candidate.minimum == pytest.approx((-12, -12, -60))
            assert candidate.maximum == pytest.approx((60, 12, 12))
            modifiers = [
                c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
            ]
            assert [len(c.references) for c in modifiers] == [1, 1, 2, 2, 14, 2]
            assert (
                sum(
                    c.to_dict()["command"] == "solid.hole"
                    for c in backend.last_commands
                )
                == 16
            )
            forge.save(design)
            forge.screenshot(output / "preview.png")
            target = output / reference.name
            copyfile(reference, target)
            imported = native_query(
                backend,
                "file.insert_step",
                {"path": str(target.resolve()), "name": "Reference", "link": False},
            )
            assert imported["content_sha256"] == hashlib.sha256(data).hexdigest()
            (ref,) = [body for body in forge.measure() if body.name != candidate.name]
            comparison = native_query(
                backend,
                "inspect.compare",
                {
                    "a": candidate.name,
                    "b": ref.name,
                    "tolerance": 0.05,
                    "spacing": 0.25,
                    "measure_regions": False,
                },
            )
            (output / "production-comparison.json").write_text(
                json.dumps(comparison, indent=2)
            )
            assert comparison["identical"]
            assert comparison["deviation"]["max_mm"] <= 0.05
            assert abs(comparison["difference"]["volume_mm3"]) <= 0.05
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            native_query(reopened, "doc.open", {"path": str(design.resolve())})
            changed = native_query(
                reopened,
                "parameters.change",
                {"name": "inside_radius_mm", "expression": 5},
            )
            assert changed["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed
            assert edited.volume_mm3 > candidate.volume_mm3
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )

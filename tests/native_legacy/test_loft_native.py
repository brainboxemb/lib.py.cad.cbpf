"""Native circular frustum and saved parameter edits."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from cbpf import Circle2D, Loft, Parameter, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-SC-LOFT-EXAMPLE", id="TEST-SC-LOFT-EXAMPLE")
def test_loft_documented_example(native_case, native_session, native_query):
    output, command = _runtime("loft_frustum")
    folder = Path(__file__).resolve().parents[2] / "examples" / "loft_frustum"
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Frustum" and body.closed
        assert body.minimum == pytest.approx((-8, -8, 0))
        assert body.maximum == pytest.approx((8, 8, 12))
        assert body.volume_mm3 == pytest.approx(math.pi * 12 * (64 + 32 + 16) / 3)
        assert len(result.created_sketches) == 2
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    _write(output, "ir", model.to_dict())
    _write(output, "execution", {**asdict(result), "status": "passed"})
    _write(
        output,
        "verification",
        {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    )
    _write(output, "session", backend.trace)
    _observe_cut_visibility(native_case, native_session, native_query)


@pytest.mark.verifies("VER-SC-LOFT-SAVED-EDIT", id="TEST-SC-LOFT-SAVED-EDIT")
def test_loft_saved_height_and_radius():
    output, command = _runtime("loft_saved_edits")
    height = Parameter("loft_height_mm", 12)
    radius = Parameter("tip_radius_mm", 4)
    with Sketch("Foot") as foot:
        Circle2D(r=8)
    with Sketch("Tip", offset=height) as tip:
        Circle2D(r=radius)
    model = Loft([foot, tip], name="Frustum")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        _, tip_id = result.created_sketches
        _verify(forge, backend, tip_id, 12, 4)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _verify(fresh, reopened, tip_id, 12, 4)
        for name, value, expected in (
            ("loft_height_mm", 16, (16, 4)),
            ("tip_radius_mm", 5, (16, 5)),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            _verify(fresh, reopened, tip_id, *expected)
        fresh.save(output / "edited.sc")
    _write(output, "session", backend.trace)
    _write(output, "reopen-session", reopened.trace)


def _verify(forge, backend, tip_id, height, radius):
    (body,) = forge.measure()
    assert body.closed and body.name == "Frustum"
    assert body.maximum == pytest.approx((8, 8, height))
    assert body.volume_mm3 == pytest.approx(
        math.pi * height * (64 + 8 * radius + radius**2) / 3
    )
    plane = _query(backend, "sketch.inspect", {"sketch": tip_id})["world_plane"]
    assert plane["origin"] == pytest.approx((0, 0, height))


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))


def _observe_cut_visibility(native_case, native_session, query):
    """Temporary #591 diagnostic; observe defaults, never accept as a fix."""
    output, command = native_case("loft_visibility_diagnostic")
    observations = {}
    for kind in ("extrude", "loft", "linked_loft"):
        linked = kind == "linked_loft"
        path = output / f"{kind}.sc"
        with native_session(output, command, f"{kind}-session.json") as backend:
            query(backend, "file.new", {})
            if linked:
                part = query(
                    backend,
                    "component.create",
                    {"name": "Part", "parent": 0, "activate": True},
                )
            query(
                backend,
                "solid.box",
                {
                    "length": 20,
                    "width": 20,
                    "height": 10,
                    "corner": [-10, -10, -5],
                    "operation": "new",
                    "body_name": "Plate",
                },
            )
            sketches = [_visibility_circle(backend, query, -6, 6)]
            if kind == "extrude":
                query(
                    backend,
                    "solid.extrude",
                    {
                        "sketch": sketches[0],
                        "distance": 12,
                        "direction": "positive",
                        "operation": "cut",
                        "targets": ["Plate"],
                    },
                )
            else:
                sketches.append(_visibility_circle(backend, query, 6, 4))
                query(
                    backend,
                    "solid.loft",
                    {
                        "sections": [{"sketch": sid} for sid in sketches],
                        "operation": "cut",
                        "targets": ["Plate"],
                    },
                )
            after_cut = _visibility_states(backend, query, sketches)
            if linked:
                query(backend, "component.activate", {"component": 0})
                copy = query(
                    backend, "occurrence.copy", {"occurrence": part["occurrence"]}
                )
                assert copy["component"] == part["component"]
                assert copy["occurrence"] != part["occurrence"]
                query(
                    backend,
                    "occurrence.move",
                    {
                        "occurrence": copy["occurrence"],
                        "capture": True,
                        "move_grounded": True,
                        "to_matrix": [
                            [1, 0, 0, 40],
                            [0, 1, 0, 0],
                            [0, 0, 1, 0],
                            [0, 0, 0, 1],
                        ],
                    },
                )
            default = _visibility_states(backend, query, sketches)
            _assert_visibility_cut_geometry(backend, kind)
            _visibility_picture(backend, output / f"{kind}-default.png")
            backend.save(path)
        with native_session(output, command, f"{kind}-reopen-session.json") as backend:
            query(backend, "doc.open", {"path": str(path)})
            reopened = _visibility_states(backend, query, sketches)
            _assert_visibility_cut_geometry(backend, kind)
            observed = {
                "sketches": sketches,
                "after_cut": after_cut,
                "default_before_save": default,
                "default_after_reopen": reopened,
            }
            if kind == "extrude":
                assert reopened == [False]
            else:
                query(
                    backend, "browser.visibility", {"items": sketches, "visible": False}
                )
                hidden = _visibility_states(backend, query, sketches)
                observed["explicit_hide"] = hidden
                assert hidden == [False, False]
                _assert_visibility_cut_geometry(backend, kind)
                _visibility_picture(backend, output / f"{kind}-hidden.png")
                hidden_path = output / f"{kind}-hidden.sc"
                backend.save(hidden_path)
                query(backend, "doc.open", {"path": str(hidden_path)})
                observed["hidden_after_reopen"] = _visibility_states(
                    backend, query, sketches
                )
                assert observed["hidden_after_reopen"] == hidden
                query(
                    backend, "browser.visibility", {"items": sketches, "visible": True}
                )
                shown = _visibility_states(backend, query, sketches)
                observed["explicit_show"] = shown
                assert shown == [True, True]
                _assert_visibility_cut_geometry(backend, kind)
            observations[kind] = observed
            _write(output, "observations", observations)


def _visibility_circle(backend, query, z, diameter):
    result = query(
        backend,
        "sketch.create",
        {
            "name": f"Section {z}",
            "plane": {
                "origin": [0, 0, z],
                "x_dir": [1, 0, 0],
                "y_dir": [0, 1, 0],
            },
            "frame": "component",
        },
    )
    query(
        backend, "sketch.circle.center", {"center": [0, 0], "diameter": diameter}
    )
    assert query(backend, "sketch.finish", {})["profiles"] == 1
    return result["sketch"]


def _visibility_states(backend, query, sketches):
    states = [
        query(backend, "sketch.inspect", {"sketch": sid})["visible"] for sid in sketches
    ]
    assert all(type(state) is bool for state in states)
    return states


def _assert_visibility_cut_geometry(backend, kind):
    if kind == "extrude":
        removed = math.pi * 9 * 10
    else:
        a, b = 35 / 12, 25 / 12
        removed = math.pi * 10 * (a * a + a * b + b * b) / 3
    centers = (0, 40) if kind == "linked_loft" else (0,)
    bodies = sorted(backend.measure(), key=lambda body: body.minimum[0])
    assert len(bodies) == len(centers)
    for body, x in zip(bodies, centers, strict=True):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(4000 - removed, abs=0.01, rel=0)
        assert body.minimum == pytest.approx((x - 10, -10, -5), abs=1e-6, rel=0)
        assert body.maximum == pytest.approx((x + 10, 10, 5), abs=1e-6, rel=0)


def _visibility_picture(backend, path):
    path.write_bytes(
        backend.screenshot(view="front", width=800, height=600, grid=False, axes=False)
    )

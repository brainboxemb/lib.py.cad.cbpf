"""Actual Center Coupler: independent source STEP comparison at three size rows."""

import json
from pathlib import Path
from time import perf_counter

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

FIXTURE = Path(__file__).parent / "fixtures" / "hub75_center_reference.json"


def test_center_coupler_matches_retained_source_and_saved_edits():
    output, command = _runtime("hub75_center")
    fixture = json.loads(FIXTURE.read_text())
    assert fixture["source_blob"] == "a33efc1531e6e14116bd667f584ff9bb5659c0a7"
    cases = {case["size"]: case for case in fixture["cases"]}
    # Independent reference features 65–81, numeric source expressions,
    # no dependency on the candidate model or its helper code.
    references = {}
    source_measurements = {}
    for size, case in cases.items():
        path = output / f"retained-{size}.step"
        forge = Forge()
        backend = SolidCraftBackend(command, workspace=output)
        forge.configure_backend(backend)
        with forge:
            _reference(backend, case)
            (body,) = forge.measure()
            assert body.closed and body.name == "Retained"
            source_measurements[size] = body.volume_mm3
            _query(
                backend,
                "file.export_step",
                {"path": str(path.resolve()), "bodies": ["Retained"]},
            )
            assert path.is_file()
        _write(output, f"source-session-{size}", backend.trace)
        references[size] = path

    source = Path(__file__).resolve().parents[2] / "examples/hub75_center/model.py"
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(source)
    assert {p.name for p in model.parameters} == {
        "size_mm",
        "wall_mm",
        "base_depth_mm",
        "guide_depth_mm",
        "fit_mm",
        "screw_d_mm",
        "screw_x_mm",
        "key_height_mm",
    }
    design = output / "model.sc"
    with forge:
        started = perf_counter()
        result = forge.execute(model)
        elapsed = perf_counter() - started
        commands = [c.to_dict() for c in backend.last_commands]
        assert result.created_bodies == ("Center",)
        assert sum(c["command"] == "solid.revolve" for c in commands) == 2
        assert sum(c["command"] == "solid.extrude" for c in commands) == 3
        assert sum(c["command"] == "solid.loft" for c in commands) == 1
        assert sum(c["command"].startswith("solid.pattern.") for c in commands) == 3
        assert sum(c["command"] == "sketch.mirror" for c in commands) == 3
        assert not any(c["command"] == "solid.combine" for c in commands)
        forge.save(design)
        forge.screenshot(output / "preview.png")
    _write(output, "session", backend.trace)
    _write(
        output,
        "candidate-metrics",
        {
            "build_seconds": elapsed,
            "source_lines": len(source.read_text().splitlines()),
            "commands": len(commands),
            "native_features": len(result.created_features),
            "source_volumes_mm3": source_measurements,
        },
    )
    _write(output, "ir", model.to_dict())

    # Use the same saved candidate design. Edit the four configuration
    # inputs, save, reopen, compare to the independently authored reference.
    current = design
    for size in (80, 60, 100, 80):
        case = cases[size]
        fresh = Forge()
        reopened = SolidCraftBackend(command, workspace=output)
        fresh.configure_backend(reopened)
        with fresh:
            _query(reopened, "doc.open", {"path": str(current.resolve())})
            changes = {
                "size_mm": size,
                "wall_mm": case["wall"],
                "base_depth_mm": case["base"],
                "guide_depth_mm": case["guide"],
            }
            changed = _query(reopened, "parameters.change", {"changes": changes})
            assert changed["errors"] == []
            (body,) = fresh.measure()
            assert body.closed and body.name == "Center"
            assert body.volume_mm3 == pytest.approx(
                source_measurements[size], abs=0.05, rel=0
            )
            current = output / f"candidate-{size}.sc"
            fresh.save(current)
            _query(
                reopened,
                "file.insert_step",
                {
                    "path": str(references[size].resolve()),
                    "name": "Reference",
                    "link": False,
                },
            )
            (ref,) = [b for b in fresh.measure() if b.name != "Center"]
            comparison = _query(
                reopened,
                "inspect.compare",
                {
                    "a": "Center",
                    "b": ref.name,
                    "tolerance": 0.05,
                    "spacing": 0.25,
                    "measure_regions": False,
                },
            )
            _write(output, f"comparison-{size}", comparison)
            assert comparison["identical"]
            assert comparison["deviation"]["max_mm"] <= 0.05
            assert abs(comparison["difference"]["volume_mm3"]) <= 0.05
        _write(output, f"reopen-session-{size}", reopened.trace)


def _reference(backend, case):
    def sketch(feature):
        spec = case["sketches"][str(feature)]
        if spec["plane"] == "XZ":
            origin = [0, spec["offset"], 0]
            y_dir = [0, 0, 1]
        else:
            origin = [0, 0, spec["offset"]]
            y_dir = [0, 1, 0]
        identity = _query(
            backend,
            "sketch.create",
            {
                "name": f"Retained {feature}",
                "plane": {
                    "origin": origin,
                    "x_dir": [1, 0, 0],
                    "y_dir": y_dir,
                },
                "frame": "component",
            },
        )["sketch"]
        for curve in spec["curves"]:
            if curve["type"] == "arc":
                _query(
                    backend,
                    "sketch.arc.three_point",
                    {
                        "start": curve["start"],
                        "through": curve["through"],
                        "end": curve["end"],
                        "connect": True,
                    },
                )
            elif curve["type"] == "line":
                _query(
                    backend,
                    "sketch.line",
                    {"points": [curve["start"], curve["end"]]},
                )
            else:
                _query(
                    backend,
                    "sketch.circle.center",
                    {"center": curve["center"], "radius": curve["radius"]},
                )
        expected_profiles = {67: 4, 69: 2}.get(feature, 1)
        assert _query(backend, "sketch.finish", {})["profiles"] == expected_profiles
        return identity

    for feature, distance, direction, operation in (
        (65, case["base"], "positive", "new"),
        (67, case["guide"] + 0.05, "negative", "join"),
        (69, case["guide"] + 0.05, "positive", "cut"),
    ):
        params = {
            "sketch": sketch(feature),
            "distance": distance,
            "direction": direction,
            "operation": operation,
        }
        if operation == "new":
            params["body_name"] = "Retained"
        else:
            params["targets"] = ["Retained"]
        _query(backend, "solid.extrude", params)

    for feature, operation in ((71, "cut"), (73, "cut"), (75, "join"), (77, "join")):
        spec = case["sketches"][str(feature)]
        x = spec["curves"][0]["start"][0]
        _query(
            backend,
            "solid.revolve",
            {
                "sketch": sketch(feature),
                "axis": {"origin": [x, 0, spec["offset"]], "dir": [0, 1, 0]},
                "angle": 360,
                "operation": operation,
                "targets": ["Retained"],
            },
        )
    _query(
        backend,
        "solid.loft",
        {
            "sections": [{"sketch": sketch(79)}, {"sketch": sketch(80)}],
            "operation": "join",
            "targets": ["Retained"],
        },
    )


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))

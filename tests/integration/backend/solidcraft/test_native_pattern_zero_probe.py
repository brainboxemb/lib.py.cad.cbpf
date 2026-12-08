"""Exploratory native boundary probe for #626; not a new public contract."""

import json
import math

import pytest

from cbpf.shared.diagnostics import ForgeError


def test_native_mixed_sketch_zero_count_probe(
    native_case, native_session, native_query
):
    """Given: A plate with mandatory and optional two-circle sketch rows.
    When: Save, reopen and edit the optional count through zero, one and three.
    Then: Measure each valid positive state and record the actual zero behavior.
    """
    output, command = native_case("mixed_sketch_zero_count_probe")
    query = native_query
    observations = []
    design = output / "initial.sc"
    with native_session(output, command) as backend:
        query(
            backend,
            "parameters.add",
            {"name": "length_mm", "expression": 250, "unit": "mm"},
        )
        query(
            backend,
            "solid.box",
            {
                "length": 80,
                "width": 80,
                "height": 4,
                "corner": [-40, -40, 0],
                "body_name": "Plate",
            },
        )
        sketch = query(
            backend, "sketch.create", {"plane": "XY", "name": "Mixed openings"}
        )["sketch"]
        patterns = {}
        for seed, x, count in (
            ("mandatory", -20, 2),
            ("optional", 20, "max(0, floor((length_mm - 91.7 mm) / 100 mm) + 1)"),
        ):
            query(
                backend,
                "sketch.circle.center",
                {"id": seed, "center": [x, -20], "radius": 2},
            )
            patterns[seed] = query(
                backend,
                "sketch.pattern.rectangular",
                {
                    "entities": [seed],
                    "count": count,
                    "spacing": 10,
                    "dir": [0, 1],
                    "alignment": "right",
                },
            )["pattern"]
        query(backend, "sketch.finish", {})
        cut = query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": 4,
                "direction": "positive",
                "operation": "cut",
                "targets": ["Plate"],
                "profiles": "all",
            },
        )["feature"]
        original = _verify(backend, query, sketch, cut, 2)
        backend.save(design)
        observations.append(
            {"initial": original, "patterns": patterns, "sketch": sketch, "cut": cut}
        )
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(design)})
        assert _verify(backend, query, sketch, cut, 2) == original
        try:
            response = query(
                backend,
                "parameters.change",
                {"name": "length_mm", "expression": "50 mm"},
            )
        except ForgeError as error:
            assert error.code == "BACKEND_COMMAND_FAILED"
            assert "pattern `count` must be a positive integer" in str(error)
            zero = {"rejected": error.to_dict()}
        else:
            pytest.fail(f"Expected pinned native zero-count rejection: {response}")
        assert _verify(backend, query, sketch, cut, 2) == original
        observations.append({"requested_count": 0, "zero": zero})
        (output / "observations.json").write_text(json.dumps(observations, indent=2))
        # Restore the positive domain without any sketch editing or Python replay.
        for value, count in ((150, 1), (350, 3), (91.7, 1), (250, 2)):
            response = query(
                backend,
                "parameters.change",
                {"name": "length_mm", "expression": f"{value} mm"},
            )
            assert response["errors"] == []
            state = _verify(backend, query, sketch, cut, count)
            for seed in ("mandatory", "optional"):
                assert state["centers"][seed] == original["centers"][seed]
            observations.append({"length_mm": value, "count": count, "state": state})
        # The rule API must not be confused with a sketch-local pattern ID.
        query(backend, "config.configure", {"params": ["length_mm"]})
        try:
            reply = query(
                backend,
                "config.rule",
                {
                    "rule": {
                        "id": "optional_pattern",
                        "name": "Optional pattern",
                        "enabled": True,
                        "condition": {
                            "type": "parameter",
                            "parameter": "length_mm",
                            "operator": "lt",
                            "expression": "91.7 mm",
                        },
                        "effect": {
                            "type": "drive_suppression",
                            "feature": patterns["optional"],
                            "value": True,
                        },
                    }
                },
            )
        except ForgeError as error:
            assert error.code == "BACKEND_COMMAND_FAILED"
            assert f"no feature named `{patterns['optional']}`" in str(error)
            observations.append({"pattern_rule_rejected": error.to_dict()})
        else:
            pytest.fail(f"Expected pinned native sketch-pattern rule rejection: {reply}")
        _verify(backend, query, sketch, cut, 2)
        (output / "observations.json").write_text(json.dumps(observations, indent=2))
        backend.save(output / "restored.sc")
    with native_session(output, command, "alternative-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "restored.sc")})
        _probe_whole_cut_alternative(backend, query, sketch, cut, patterns["optional"])
        state = _verify(backend, query, sketch, cut, 1)
        observations.append({"whole_cut_restored": state})
        (output / "observations.json").write_text(json.dumps(observations, indent=2))


def _probe_whole_cut_alternative(backend, query, sketch, cut, pattern):
    # A positive clamp cannot remove the original optional hole.
    query(backend, "sketch.edit", {"sketch": sketch})
    edited = query(
        backend,
        "sketch.pattern.rectangular",
        {
            "pattern": pattern,
            "count": "max(1, floor((length_mm - 91.7 mm) / 100 mm) + 1)",
        },
    )
    assert edited["pattern"] == pattern
    query(backend, "sketch.finish", {})
    changed = query(
        backend, "parameters.change", {"name": "length_mm", "expression": "50 mm"}
    )
    assert changed["errors"] == []
    _verify(backend, query, sketch, cut, 1)
    changed = query(
        backend, "parameters.change", {"name": "length_mm", "expression": "250 mm"}
    )
    assert changed["errors"] == []
    _verify(backend, query, sketch, cut, 2)
    # A native rule can switch the whole cut, but must not be presented as a
    # sketch-local switch: it also removes the two mandatory openings.
    query(
        backend,
        "config.rule",
        {
            "rules": [
                {
                    "id": f"whole_cut_{operator}",
                    "name": f"Whole cut {operator}",
                    "enabled": True,
                    "condition": {
                        "type": "parameter",
                        "parameter": "length_mm",
                        "operator": operator,
                        "expression": "91.7 mm",
                    },
                    "effect": {
                        "type": "drive_suppression",
                        "feature": cut,
                        "value": suppressed,
                    },
                }
                for operator, suppressed in (("lt", True), ("ge", False))
            ]
        },
    )
    changed = query(
        backend, "parameters.change", {"name": "length_mm", "expression": "50 mm"}
    )
    assert changed["errors"] == []
    suppressed = query(backend, "timeline.inspect", {"feature": cut})
    assert suppressed["id"] == cut and suppressed["suppressed"] is True
    state = _observe(backend, query, sketch, cut)
    assert state["profiles"] == 3  # mandatory pair plus retained optional seed
    assert state["closed"] and state["body"] == "Plate"
    assert state["volume"] == pytest.approx(80 * 80 * 4)  # all holes lost
    changed = query(
        backend, "parameters.change", {"name": "length_mm", "expression": "150 mm"}
    )
    assert changed["errors"] == []
    assert query(backend, "timeline.inspect", {"feature": cut})["suppressed"] is False


def _observe(backend, query, sketch, cut):
    inspected = query(backend, "sketch.inspect", {"sketch": sketch})
    circles = [
        c
        for c in inspected["curves"]
        if c["type"] == "circle" and not c.get("construction")
    ]
    (body,) = backend.measure()
    feature = query(backend, "timeline.inspect", {"feature": cut})
    return {
        "centers": {
            c["id"]: [round(value, 6) for value in c["center_at"]] for c in circles
        },
        "radii": sorted(c["radius"] for c in circles),
        "profiles": len(inspected["profiles"]),
        "closed": body.closed,
        "volume": body.volume_mm3,
        "minimum": list(body.minimum),
        "maximum": list(body.maximum),
        "body": body.name,
        "feature": feature["id"],
    }


def _verify(backend, query, sketch, cut, count):
    state = _observe(backend, query, sketch, cut)
    expected = {(-20, -20), (-20, -10)} | {
        (20, -20 + index * 10) for index in range(count)
    }
    assert {tuple(center) for center in state["centers"].values()} == expected
    assert state["profiles"] == len(expected)
    assert state["radii"] == pytest.approx([2] * len(expected))
    assert state["closed"] and state["body"] == "Plate"
    assert state["feature"] == cut
    assert state["minimum"] == pytest.approx((-40, -40, 0))
    assert state["maximum"] == pytest.approx((40, 40, 4))
    assert state["volume"] == pytest.approx((80 * 80 - len(expected) * math.pi * 4) * 4)
    return state

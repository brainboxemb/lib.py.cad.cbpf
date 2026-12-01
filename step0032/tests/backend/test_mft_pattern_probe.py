"""Exploratory native pattern/profile behavior; not a public Forge API."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import Box, Face, Faces
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("selection", ["all", "explicit"])
def test_mft_pattern_probe(selection):
    output, command = _runtime(f"mft_pattern_probe_{selection}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            source = Box(840, 540, 15, name="Plate").to_ir()
            result = forge.execute(ModelIR((source,)))
            (body_id,) = result.created_bodies
            face = backend._resolve_face(Face(source, Faces.TOP), body_id)
            for name, value, unit in (
                ("nx_count", 9, ""),
                ("ny_count", 7, ""),
                ("pitch_mm", 76, "mm"),
                ("hole_mm", 20, "mm"),
            ):
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": value, "unit": unit},
                )
            sketch = _query(
                backend,
                "sketch.create",
                {
                    "name": "Hole grid",
                    "plane": {
                        "face": list(face.point),
                        "body": face.body,
                        "index": face.index,
                    },
                    "project_edges": False,
                },
            )["sketch"]
            (seed,) = _query(
                backend,
                "sketch.circle.center",
                {"center": [0, 0], "diameter": "hole_mm"},
            )["curves"]
            pattern = _query(
                backend,
                "sketch.pattern.rectangular",
                {
                    "entities": [seed],
                    "count": "nx_count",
                    "count2": "ny_count",
                    "spacing": "pitch_mm",
                    "spacing2": "pitch_mm",
                    "dir": [1, 0],
                    "dir2": [0, 1],
                    "alignment": "center",
                    "alignment2": "center",
                },
            )
            _query(backend, "sketch.finish", {})
            before = _grid(backend, sketch, 9, 7, 76)
            evidence["pattern"] = pattern
            evidence["before"] = _records(before)
            excluded = {(-4, -3), (4, 3)}
            profiles = (
                "all"
                if selection == "all"
                else [
                    {"curves": [identity]}
                    for index, identity in before.items()
                    if index not in excluded
                ]
            )
            evidence["profiles"] = profiles
            cut = _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "operation": "cut",
                    "direction": "negative",
                    "through_all": True,
                    "targets": [body_id],
                    "profiles": profiles,
                },
            )
            evidence["cut"] = cut
            initial_count = 63 if selection == "all" else 61
            assert _hole_count(forge) == initial_count
            forge.save(output / "initial.sc")
            forge.screenshot(output / "preview.png")

            changed = _query(
                backend,
                "parameters.change",
                {"name": "pitch_mm", "expression": 70},
            )
            evidence["pitch_change"] = changed
            assert changed["errors"] == []
            moved = _grid(backend, sketch, 9, 7, 70)
            evidence["pitch_edit"] = _records(moved)
            evidence["pitch_ids_preserved"] = before == moved
            assert _hole_count(forge) == initial_count

            expanded = _query(
                backend,
                "parameters.change",
                {"name": "nx_count", "expression": 11},
            )
            evidence["count_change"] = expanded
            assert expanded["errors"] == []
            larger = _grid(backend, sketch, 11, 7, 70)
            evidence["count_edit"] = _records(larger)
            evidence["surviving_ids_same_grid_index"] = sum(
                larger.get(index) == identity for index, identity in moved.items()
            )
            assert evidence["surviving_ids_same_grid_index"] == 63
            assert evidence["pitch_ids_preserved"]
            count = _hole_count(forge)
            evidence["holes_after_expansion"] = count
            assert count == (77 if selection == "all" else 61)
            evidence["count_behavior"] = "native recompute succeeded"
            forge.save(output / "expanded.sc")
        finally:
            (output / "pattern-evidence.json").write_text(
                json.dumps(evidence, indent=2)
            )
            (output / "session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )
            print("PATTERN PROBE:", json.dumps(evidence))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(
                reopened, "doc.open", {"path": str(output / "expanded.sc")}
            )
            persisted = _grid(reopened, sketch, 11, 7, 70)
            assert persisted == larger
            assert _hole_count(fresh) == count
            evidence["reopened_ids_preserved"] = True
            reduced = _query(
                reopened,
                "parameters.change",
                {"name": "nx_count", "expression": 7},
            )
            evidence["reduction"] = reduced
            if selection == "all":
                assert reduced["errors"] == []
            if not reduced["errors"]:
                smaller = _grid(reopened, sketch, 7, 7, 70)
                evidence["reduced_ids"] = _records(smaller)
                evidence["surviving_ids_after_reduction"] = sum(
                    larger.get(index) == identity for index, identity in smaller.items()
                )
                reduced_holes = _hole_count(fresh)
                evidence["holes_after_reduction"] = reduced_holes
                if selection == "all":
                    assert reduced_holes == 49
                fresh.save(output / "reduced.sc")
            else:
                evidence["reduction_behavior"] = "native recompute errors"
        finally:
            (output / "pattern-evidence.json").write_text(
                json.dumps(evidence, indent=2)
            )
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def test_native_derived_count_with_unit_cancellation():
    output, command = _runtime("derived_pattern_count_probe")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            for name, expression, unit in (
                ("width_cm", "70 cm", "cm"),
                ("margin_mm", 40, "mm"),
                ("pitch_mm", 76, "mm"),
                (
                    "nx_count",
                    "floor((width_cm - 2 * margin_mm) / pitch_mm) + 1",
                    "",
                ),
            ):
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": expression, "unit": unit},
                )
            before = _table(backend)
            assert before["width_cm"]["value"] == pytest.approx(700)
            assert before["nx_count"]["unit"] == ""
            assert before["nx_count"]["value"] == 9
            sketch = _query(
                backend, "sketch.create", {"name": "Derived grid", "plane": "XY"}
            )["sketch"]
            (seed,) = _query(
                backend, "sketch.circle.center", {"center": [0, 0], "diameter": 20}
            )["curves"]
            _query(
                backend,
                "sketch.pattern.rectangular",
                {
                    "entities": [seed],
                    "count": "nx_count",
                    "spacing": "pitch_mm",
                    "alignment": "center",
                },
            )
            _query(backend, "sketch.finish", {})
            original = _grid(backend, sketch, 9, 1, 76)
            changed = _query(
                backend,
                "parameters.change",
                {"name": "width_cm", "expression": "85 cm"},
            )
            assert changed["errors"] == []
            after = _table(backend)
            assert after["width_cm"]["value"] == pytest.approx(850)
            assert after["nx_count"]["value"] == 11
            expanded = _grid(backend, sketch, 11, 1, 76)
            assert all(expanded[index] == identity for index, identity in original.items())
            forge.save(output / "model.sc")
            (output / "derived-count-evidence.json").write_text(
                json.dumps(
                    {"before": before, "after": after,
                     "initial": _records(original), "expanded": _records(expanded)},
                    indent=2,
                )
            )
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))



@pytest.mark.parametrize("suppress_seed", [False, True])
def test_pattern_construction_suppression_probe(suppress_seed):
    output, command = _runtime(f"pattern_suppression_{suppress_seed}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            source = Box(840, 540, 15, name="Plate").to_ir()
            (body,) = forge.execute(ModelIR((source,))).created_bodies
            face = backend._resolve_face(Face(source, Faces.TOP), body)
            for name, val, unit in (("nx_count", 9, ""), ("pitch_mm", 76, "mm")):
                _query(backend, "parameters.add", {"name": name, "expression": val, "unit": unit})
            sketch = _query(backend, "sketch.create", {
                "name": "Suppression", "plane": {
                    "face": list(face.point), "body": face.body, "index": face.index
                }, "project_edges": False
            })["sketch"]
            (seed,) = _query(backend, "sketch.circle.center", {"center": [0, 0], "diameter": 20})["curves"]
            pattern = _query(backend, "sketch.pattern.rectangular", {
                "entities": [seed], "count": "nx_count", "count2": 7,
                "spacing": "pitch_mm", "alignment": "center", "alignment2": "center"
            })
            before = _grid(backend, sketch, 9, 7, 76)
            excluded = [(0, 0), (1, 1)] if suppress_seed else [(-2, -2), (2, 2)]
            selected = [before[i] for i in excluded]
            evidence.update(pattern=pattern, selected=selected, excluded=excluded)
            _query(backend, "sketch.construction", {"curves": selected, "value": True})
            evidence["constructed"] = _query(backend, "sketch.inspect", {"sketch": sketch})
            _query(backend, "sketch.finish", {})
            _query(backend, "solid.extrude", {
                "sketch": sketch, "operation": "cut", "direction": "negative",
                "through_all": True, "targets": [body], "profiles": "all"
            })
            evidence["initial_holes"] = _hole_count(forge)
            for name, val, label in [
                ("pitch_mm", 70, "pitch"), ("nx_count", 11, "expand"),
                ("nx_count", 7, "shrink_surviving")
            ]:
                changed = _query(backend, "parameters.change", {"name": name, "expression": val})
                evidence[label] = {"change": changed, "sketch": _query(backend, "sketch.inspect", {"sketch": sketch})}
                if not changed["errors"]:
                    evidence[label]["holes"] = _hole_count(forge)
            forge.save(output / "model.sc")
        finally:
            (output / "suppression-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            evidence["reopen"] = _query(reopened, "sketch.inspect", {"sketch": sketch})
            remaining = [c["id"] for c in evidence["reopen"]["curves"] if c.get("construction")]
            if remaining:
                _query(reopened, "sketch.edit", {"sketch": sketch})
                _query(reopened, "sketch.construction", {"sketch": sketch, "curves": remaining, "value": False})
                _query(reopened, "sketch.finish", {})
                evidence["reenabled"] = _query(reopened, "sketch.inspect", {"sketch": sketch})
                evidence["reenabled_holes"] = _hole_count(fresh)
        finally:
            (output / "suppression-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _grid(backend, sketch, nx, ny, pitch):
    inspected = _query(backend, "sketch.inspect", {"sketch": sketch})
    circles = [
        curve for curve in inspected["curves"] if curve["type"] == "circle"
    ]
    assert len(circles) == nx * ny
    assert len(inspected["profiles"]) == nx * ny
    indexed = {}
    for curve in circles:
        x, y = curve["center_at"]
        i, j = round(x / pitch), round(y / pitch)
        assert [x, y] == pytest.approx([i * pitch, j * pitch], abs=1e-5)
        assert curve["radius"] == pytest.approx(10)
        assert (i, j) not in indexed
        indexed[i, j] = curve["id"]
    assert set(indexed) == {
        (i, j)
        for i in range(-(nx // 2), nx // 2 + 1)
        for j in range(-(ny // 2), ny // 2 + 1)
    }
    return indexed


def _records(indexed):
    return [{"index": list(index), "id": identity} for index, identity in indexed.items()]


def _hole_count(forge):
    (body,) = forge.measure()
    assert body.closed
    count = (840 * 540 * 15 - body.volume_mm3) / (math.pi * 100 * 15)
    assert count == pytest.approx(round(count), abs=1e-5)
    return round(count)

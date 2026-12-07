"""Native pattern placement, source identity and mixed sketch construction."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from cbpf import ArcTo, Axis, Box, Circle2D, Close, LineTo, Path2D, Sketch, Start
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.backend.solidcraft.commands.sketch_pattern import SketchPatternCommand
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.verifies(
    "VER-SKPAT-NATIVE-LINEAR-ALIGNMENT", id="TEST-SKPAT-NATIVE-LINEAR-ALIGNMENT"
)
def test_sketch_linear_alignment_and_source_identity():
    output, command = _runtime("sketch_alignment_matrix")
    rows = (
        ("start", False, 4, 10, (0, 10, 20, 30)),
        ("end", False, 4, 10, (-30, -20, -10, 0)),
        ("center", False, 5, 10, (-20, -10, 0, 10, 20)),
        ("center", False, 4, 10, (-10, 0, 10, 20)),
        ("center", True, 4, 10, (-20, -10, 0, 10)),
        ("start", False, 4, -10, (-30, -20, -10, 0)),
        ("end", True, 4, 10, (0, 10, 20, 30)),
    )
    with Sketch("Alignment matrix") as sketch:
        for index, (alignment, reverse, count, spacing, _) in enumerate(rows):
            seed = Circle2D(d=4).move(y=40 * index)
            sketch.linear_pattern(
                seed,
                count=count,
                spacing=spacing,
                alignment=alignment,
                reversed=reverse,
            )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((sketch.to_ir(),)))
        (identity,) = result.created_sketches
        observed = _query(backend, "sketch.inspect", {"sketch": identity})
        circles = {
            c["id"]: tuple(round(x, 6) for x in c["center_at"])
            for c in observed["curves"]
            if c["type"] == "circle" and not c["construction"]
        }
        commands = [
            c for c in backend.last_commands if isinstance(c, SketchPatternCommand)
        ]
        assert len(commands) == len(rows)
        expected = set()
        for index, (_, _, _, _, offsets) in enumerate(rows):
            y = index * 40
            expected.update((x, y) for x in offsets)
            (source,) = commands[index].entities
            assert circles[source] == (0, y)
        assert set(circles.values()) == expected
        assert len(circles) == sum(row[2] for row in rows)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.verifies(
    "VER-SKPAT-NATIVE-ANGULAR-GRID", id="TEST-SKPAT-NATIVE-ANGULAR-GRID"
)
def test_sketch_circular_and_rectangular_alignment():
    output, command = _runtime("sketch_circular_grid_alignment")
    rows = (
        ("start", 3, 120, False, (0, 60, 120)),
        ("end", 3, 120, False, (-120, -60, 0)),
        ("center", 3, 120, False, (-60, 0, 60)),
        ("center", 4, 120, False, (-40, 0, 40, 80)),
        ("center", 4, 120, True, (-80, -40, 0, 40)),
        ("start", 4, 360, False, (0, 90, 180, 270)),
    )
    expected = set()
    with Sketch("Angular and grid alignment") as sketch:
        for i, (alignment, count, angle, reverse, angles) in enumerate(rows):
            origin = 150 * i
            seed = Circle2D(d=4).move(origin + 30, 0)
            sketch.circular_pattern(
                seed,
                count=count,
                center=(origin, 0),
                angle=angle,
                alignment=alignment,
                reversed=reverse,
            )
            expected.update(
                (
                    round(origin + 30 * math.cos(math.radians(a)), 6),
                    round(30 * math.sin(math.radians(a)), 6),
                )
                for a in angles
            )
        grid = Circle2D(d=4).move(0, 150)
        sketch.rectangular_pattern(
            grid,
            count=(4, 3),
            spacing=(10, 15),
            alignment=("start", "end"),
            reversed=(True, False),
        )
        expected.update((-i * 10, 150 - j * 15) for i in range(4) for j in range(3))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((sketch.to_ir(),)))
        (identity,) = result.created_sketches
        observed = _query(backend, "sketch.inspect", {"sketch": identity})
        circles = {
            c["id"]: tuple(round(x, 6) for x in c["center_at"])
            for c in observed["curves"]
            if c["type"] == "circle" and not c["construction"]
        }
        assert set(circles.values()) == expected
        assert len(circles) == len(expected)
        commands = [
            c for c in backend.last_commands if isinstance(c, SketchPatternCommand)
        ]
        assert [command.kind for command in commands] == [
            "sketch.pattern.circular"
        ] * len(rows) + ["sketch.pattern.rectangular"]
        for i, native in enumerate(commands[:-1]):
            (source,) = native.entities
            assert circles[source] == (150 * i + 30, 0)
        (source,) = commands[-1].entities
        assert circles[source] == (0, 150)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.verifies(
    "VER-SKPAT-NATIVE-MIXED-MIRROR", id="TEST-SKPAT-NATIVE-MIXED-MIRROR"
)
def test_mixed_patterns_and_double_mirror():
    output, command = _runtime("mixed_pattern_double_mirror")
    with Sketch("Guide patterns") as sketch:
        guide = Path2D(
            [
                Start(10, 10),
                LineTo(30, 10),
                ArcTo(end=(30, 20), through=(35, 15)),
                LineTo(10, 20),
                Close(),
            ]
        )
        pair = sketch.mirror(guide, Axis.X)
        sketch.mirror(guide, Axis.Y)
        sketch.mirror(pair, Axis.Y)
        hole = Circle2D(d=4).move(60, 60)
        sketch.circular_pattern(hole, count=2)
        row = Circle2D(d=6).move(60, -60)
        sketch.linear_pattern(row, count=3, spacing=15)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    try:
        with forge:
            result = forge.execute(ModelIR((sketch.to_ir(),)))
            (identity,) = result.created_sketches
            observed = _query(backend, "sketch.inspect", {"sketch": identity})
            normal = [c for c in observed["curves"] if not c["construction"]]
            assert len(normal) == 21
            assert len(observed["profiles"]) == 9
            guides = [p for p in observed["profiles"] if len(p["curves"]) == 4]
            assert len(guides) == 4
            centers = {
                (round(x, 6), round(y, 6))
                for x, y in (p["centroid_sketch"] for p in guides)
            }
            assert len(centers) == 4
            for x, y in centers:
                assert (-x, y) in centers and (x, -y) in centers
            assert all(
                p["area_mm2"] == pytest.approx(200 + 12.5 * math.pi) for p in guides
            )
            circles = {
                tuple(round(x, 6) for x in c["center_at"])
                for c in normal
                if c["type"] == "circle"
            }
            assert circles == {(60, 60), (-60, -60), (60, -60), (75, -60), (90, -60)}
            forge.save(output / "model.sc")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.verifies(
    "VER-SOLPAT-NATIVE-LINEAR-ALIGNMENT", id="TEST-SOLPAT-NATIVE-LINEAR-ALIGNMENT"
)
def test_solid_alignment_matrix():
    output, command = _runtime("solid_alignment_matrix")
    rows = (
        ("start", False, 4, (0, 10, 20, 30)),
        ("end", False, 4, (-30, -20, -10, 0)),
        ("center", False, 5, (-20, -10, 0, 10, 20)),
        ("center", False, 4, (-10, 0, 10, 20)),
        ("center", True, 4, (-20, -10, 0, 10)),
        ("start", True, 4, (-30, -20, -10, 0)),
    )
    models = []
    expected = set()
    for i, (alignment, reverse, count, offsets) in enumerate(rows):
        seed = Box(4, 4, 4, name=f"Seed{i}").move(y=i * 40)
        models.append(
            seed.linear_pattern(
                count=count,
                spacing=10,
                direction=Axis.X,
                alignment=alignment,
                reversed=reverse,
            )
        )
        expected.update((x, i * 40, 0) for x in offsets)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR(tuple(model.to_ir() for model in models)))
        bodies = forge.measure()
        centers = {
            b.name: tuple(
                round((lo + hi) / 2, 6) for lo, hi in zip(b.minimum, b.maximum)
            )
            for b in bodies
        }
        assert len(bodies) == len(expected)
        assert all(b.closed and b.volume_mm3 == pytest.approx(64) for b in bodies)
        assert set(centers.values()) == expected
        for i in range(len(rows)):
            assert centers[f"Seed{i}"] == (0, i * 40, 0)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

"""Measure public guided solids after reopening the saved model."""

import math

import pytest

from cbpf import Box, Circle2D, Coil, Parameter, Plane, Rectangle2D, Sketch
from cbpf.ir import ModelIR


@pytest.mark.parametrize(
    "kind,bend",
    [
        (k, b)
        for k in ("scale", "sweep", "rod", "tube")
        for b in (False, True)
        if k != "scale" or not b
    ],
)
@pytest.mark.verifies("VER-PROFILE-PATH-REPLAY", id="TEST-GUIDE-REPLAY")
def test_guide_replay(kind, bend, native_case, native_session, native_query):
    """Given: A closed section or round stock and a line with optional tangent arc.
    When: Save, reopen and change the section or scale independently.
    Then: The volume follows the guide length and the witness remains intact.
    """
    output, command = native_case(f"guided_{kind}_{bend}")
    size = (
        Parameter("ratio", 2, unit="") if kind == "scale" else Parameter("size_mm", 2)
    )
    with Sketch("Guide", plane=Plane.XZ) as guide:
        if bend:
            guide.chain(start=(0, 0)).line_to((0, -20)).tangent_arc_to(
                (30, -50)
            ).finish()
        else:
            guide.line(start=(0, 0), end=(0, -Parameter("length_mm", 20)))
    if kind in ("scale", "sweep"):
        with Sketch("Section") as section:
            if kind == "scale":
                Rectangle2D(4, 2)
            else:
                Circle2D(r=size)
        model = section.sweep(
            path=guide, scale=size if kind == "scale" else 1, name="Result"
        )
    else:
        model = guide.pipe(
            d=size,
            wall=Parameter("wall_mm", 0.5) if kind == "tube" else None,
            name="Result",
        )

    def expected(values):
        length = values.get("length_mm", 20) + (15 * math.pi if bend else 0)
        if kind == "scale":
            ratio = values["ratio"]
            return length * 8 * (1 + ratio + ratio**2) / 3
        r = values["size_mm"] / (1 if kind == "sweep" else 2)
        bore = r - values["wall_mm"] if kind == "tube" else 0
        return length * math.pi * (r * r - bore * bore)

    edits = {"ratio" if kind == "scale" else "size_mm": (2, 3)}
    if not bend:
        edits["length_mm"] = (20, 28)
    if kind == "tube":
        edits["wall_mm"] = (0.5, 0.3)
    _replay(model, output, command, edits, expected, native_session, native_query)


@pytest.mark.parametrize("custom", [True, False])
@pytest.mark.parametrize("omit", ["height", "pitch", "turns"])
@pytest.mark.verifies("VER-PROFILE-PATH-REPLAY", id="TEST-COIL-REPLAY")
def test_coil_replay(custom, omit, native_case, native_session, native_query):
    """Given: A circular wire or radial square and two independent quantities.
    When: Edit each supplied quantity independently after reopening.
    Then: Screw volume and axial reach follow the derived turn count and rise.
    """
    output, command = native_case(f"coil_{custom}_{omit}")
    edits = {"height": (24, 20), "pitch": (8, 10), "turns": (3, 2.5)}
    del edits[omit]
    args = {
        k: Parameter(k, v[0], unit="" if k == "turns" else "mm")
        for k, v in edits.items()
    }
    if custom:
        with Sketch("Section", plane=Plane.YZ) as section:
            Rectangle2D(1, 1).move(x=10.5)
        model = section.coil(**args, name="Result")
    else:
        model = Coil(d=40, section_d=2, **args, name="Result")

    def expected(values):
        turns = (
            values["turns"] if "turns" in values else values["height"] / values["pitch"]
        )
        return 2 * math.pi * turns * (10.5 if custom else 20 * math.pi)

    _replay(
        model,
        output,
        command,
        edits,
        expected,
        native_session,
        native_query,
        0.5 if custom else 1,
    )


def _replay(model, output, command, edits, expected, session, query, reach=None):
    path = output / "model.sc"
    witness = Box(2, 2, 2, name="Witness").move(x=100)
    values = {k: v[0] for k, v in edits.items()}

    def check(backend):
        bodies = {b.name: b for b in backend.measure()}
        assert set(bodies) == {"Result", "Witness"}
        assert bodies["Witness"].volume_mm3 == pytest.approx(8)
        body = bodies["Result"]
        assert body.closed and body.volume_mm3 == pytest.approx(
            expected(values), rel=1e-3
        )
        if reach:
            rise = (
                values["height"]
                if "height" in values
                else values["pitch"] * values["turns"]
            )
            assert body.minimum[2] == pytest.approx(-reach, abs=1e-5)
            assert body.maximum[2] == pytest.approx(rise + reach, abs=1e-5)
        assert query(backend, "timeline.inspect", {"feature": feature})["id"] == feature

    with session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((witness.to_ir(), model.to_ir())))
        feature = executed.created_features[-1]
        check(backend)
        backend.save(path)
    with session(output, command, role="verify") as backend:
        query(backend, "doc.open", {"path": str(path)})
        check(backend)
        for key, (original, changed) in edits.items():
            for value in (changed, original):
                assert (
                    query(
                        backend, "parameters.change", {"name": key, "expression": value}
                    )["errors"]
                    == []
                )
                values[key] = value
                check(backend)

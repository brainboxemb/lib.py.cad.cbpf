"""Execute exact applied Draft tool repeats through the CBPF adapter."""

import math

import pytest

from cbpf.ir import BoxIR, DraftIR, ModelIR, Shape3DIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, FeatureMirrorIR
from cbpf.shared.geometry import Faces, Plane


@pytest.mark.parametrize("initial_count", [1, 3])
@pytest.mark.verifies("VER-DRAFT-REPEAT-JOIN-GEOMETRY", id="TEST-DRAFT-JOIN-REPEAT")
def test_drafted_join_repeat(initial_count, native_case, native_session, native_query):
    """Given: A direct drafted join initially repeated once or three times.
    When: Change angle, count and pitch and reopen the saved model.
    Then: The exact consuming join and independently measured geometry persist.
    """
    _verify_repeat("join", initial_count, native_case, native_session, native_query)


@pytest.mark.parametrize("initial_count", [1, 3])
@pytest.mark.verifies(
    "VER-DRAFT-REPEAT-MIRROR-GEOMETRY", id="TEST-DRAFT-CUT-ROW-MIRROR"
)
def test_drafted_cut_row_mirror(
    initial_count, native_case, native_session, native_query
):
    """Given: A direct drafted cut and its own row initially once or three times.
    When: Mirror both exact features and edit count, angle and pitch.
    Then: The original and reflected sections remain correct after every reopen.
    """
    _verify_repeat("cut", initial_count, native_case, native_session, native_query)


def _verify_repeat(operation, initial_count, native_case, native_session, native_query):
    """Given: A closed stock and a separately drafted, consumed tool.
    When: Repeat the exact Combine and mirror the cut row if applicable.
    Then: The stock alone retains the expected sections and editable history.
    """
    output, command = native_case(f"draft_combine_replay_{operation}_{initial_count}")
    design = output / "model.sc"
    cut = operation == "cut"
    stock = Shape3DIR(BoxIR(44, 60, 12), position=(0, 0, 6), name="Stock")
    blank = Shape3DIR(
        BoxIR(20, 8, 6), position=(12, -15, 7 if cut else 14), name="Tool"
    )
    angle = ParameterIR("draft_deg", LiteralIR(3), "deg")
    tool = Shape3DIR(
        DraftIR(
            blank,
            angle,
            (Faces.FRONT, Faces.BACK),
            ConstructionPlaneIR(Plane.YZ, moves=((2, 0, 0),)),
            (1, 0, 0),
        ),
        name="Tool",
    )
    combined = Shape3DIR(BooleanIR(stock, tool, operation), name="Stock")
    count = ParameterIR("repeat_count", LiteralIR(initial_count), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(15), "mm")
    selector = {"operation_refs": (0,)}
    row = Shape3DIR(
        BodyPatternIR(combined, "linear", (count,), (pitch,), (0, 1, 0), **selector),
        name="Stock",
    )
    root = (
        Shape3DIR(FeatureMirrorIR(row, Plane.YZ, (1, 0)), name="Stock") if cut else row
    )
    other = Shape3DIR(BoxIR(5, 5, 5), position=(50, 0, 0), name="Other")

    def verify(backend, angle, count, mirrored, pitch=15):
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Other"}
        body, unrelated = measured["Stock"], measured["Other"]
        assert body.closed and unrelated.closed
        assert unrelated.volume_mm3 == pytest.approx(125)
        assert unrelated.minimum == pytest.approx((47.5, -2.5, -2.5))
        assert unrelated.maximum == pytest.approx((52.5, 2.5, 2.5))
        factor = math.tan(math.radians(angle))
        delta = 20 * (6 if cut else 5) * (8 - 20 * factor)
        expected = 44 * 60 * 12 + (-1 if cut else 1) * count * delta
        if mirrored:
            expected -= count * delta
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum == pytest.approx((-22, -30, 0), abs=1e-5)
        assert body.maximum == pytest.approx((22, 30, 12 if cut else 17), abs=1e-5)
        samples = [
            (x * row_sign, x, -15 + station * pitch, side)
            for row_sign in ((1, -1) if mirrored else (1,))
            for x in (4, 12, 20)
            for station in range(count)
            for side in (-1, 1)
        ]
        z = 7 if cut else 14
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Stock"],
                "clouds": False,
                "rays": [
                    {
                        "origin": [x, y if cut else y + side * 7, z],
                        "dir": [0, side if cut else -side, 0],
                    }
                    for x, _, y, side in samples
                ],
            },
        )["hits"]
        assert len(hits) == len(samples)
        for hit, (x, original_x, y, side) in zip(hits, samples, strict=True):
            half = 4 - (original_x - 2) * factor
            assert hit["point"] == pytest.approx([x, y + side * half, z], abs=1e-5)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(ModelIR((root, other)))
        assert set(result.created_bodies) == {"Stock", "Other"}
        commands = [item.to_dict() for item in backend.last_commands]
        (combine,) = [row for row in commands if row["command"] == "solid.combine"]
        assert combine["params"]["operation"] == operation
        assert combine["params"]["target"] == "Stock"
        assert combine["params"]["tools"] == ["Tool"]
        assert combine["params"]["keep_tools"] is False
        (repeated,) = [
            row for row in commands if row["command"] == "solid.pattern.rectangular"
        ]
        name = _feature_name(backend, native_query, "solid.combine")
        assert repeated["params"]["features"] == [name]
        assert repeated["params"]["count1"] == "repeat_count"
        assert repeated["params"]["spacing1"] == "pitch_mm"
        if cut:
            (reflected,) = [row for row in commands if row["command"] == "solid.mirror"]
            pattern_name = _feature_name(
                backend, native_query, "solid.pattern.rectangular"
            )
            assert reflected["params"]["features"] == [name, pattern_name]
        verify(backend, 3, initial_count, cut)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 3, initial_count, cut)
        for name, value, angle, count, pitch in (
            ("draft_deg", "-3 deg", -3, initial_count, 15),
            ("repeat_count", 2, -3, 2, 15),
            ("repeat_count", 1, -3, 1, 15),
            ("repeat_count", 3, -3, 3, 15),
            ("pitch_mm", "12 mm", -3, 3, 12),
            ("pitch_mm", "15 mm", -3, 3, 15),
            ("draft_deg", "3 deg", 3, 3, 15),
            ("repeat_count", initial_count, 3, initial_count, 15),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            verify(backend, angle, count, cut, pitch)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, angle, count, cut, pitch)


def _feature_name(backend, native_query, command):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == command
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    applied = backend._payload(response["result"])
    identity = applied["feature"]
    assert type(identity) is int and identity >= 0
    return native_query(backend, "timeline.inspect", {"feature": identity})["name"]

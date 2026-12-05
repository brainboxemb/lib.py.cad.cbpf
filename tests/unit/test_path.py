import pytest

from forge import (
    ArcBy,
    ArcTo,
    Close,
    Down,
    ForgeError,
    Left,
    LineBy,
    LineTo,
    Parameter,
    Path2D,
    Polygon2D,
    Right,
    Sketch,
    Start,
    Up,
)
from forge.backend.solidcraft.translators.sketch import SketchTranslator


def test_equivalent_absolute_relative_and_polygon():
    points = [(0, 0), (60, 0), (60, 20, 2), (0, 20)]
    polygon = Polygon2D(points)
    relative = Path2D([Start(0, 0), Right(60), Up(20), Left(60, radius=2), Close()])
    absolute = Path2D(
        [
            Start(0, 0),
            LineTo(60, 0),
            LineBy(0, 20),
            LineTo(0, 20, radius=2),
            Down(20),
            Close(),
        ]
    )
    assert relative.to_ir() == absolute.to_ir() == polygon.to_ir()
    assert relative.segments.names == (
        "line1",
        "line2",
        "fillet_vertex3",
        "line3",
        "line4",
    )


def test_arc_names_and_batched_straight_runs():
    with Sketch() as sketch:
        path = Path2D(
            [
                Start(0, 0),
                Right(60),
                ArcBy(through=(5, 10), end=(0, 20)),
                Left(40),
                Up(20, radius=2),
                Left(20),
                Close(),
            ]
        )
        assert path.segments.names == (
            "line1",
            "arc1",
            "line2",
            "fillet_vertex4",
            "line3",
            "line4",
            "line5",
        )
    commands = SketchTranslator().translate(sketch.to_ir())
    assert len(commands) == 6
    assert commands[1].to_dict() == {
        "command": "sketch.line",
        "params": {"points": [[0, 0], [60, 0]], "closed": False},
    }
    assert commands[2].to_dict() == {
        "command": "sketch.arc.three_point",
        "params": {
            "start": [60, 0],
            "through": [65, 10],
            "end": [60, 20],
            "connect": True,
        },
    }
    assert commands[3].to_dict()["params"]["points"] == [
        [60, 20],
        [20, 20],
        [20, 40],
        [0, 40],
        [0, 0],
    ]


def test_absolute_arc_matches_relative():
    a = Path2D(
        [
            Start(0, 0),
            Right(40),
            ArcBy(through=(10, 10), end=(0, 20)),
            Left(40),
            Close(),
        ]
    )
    b = Path2D(
        [
            Start(0, 0),
            Right(40),
            ArcTo(through=(50, 10), end=(40, 20)),
            Left(40),
            Close(),
        ]
    )
    assert a.to_ir() == b.to_ir()


@pytest.mark.parametrize(
    "elements",
    [
        [Start(0, 0), Right(10), Up(10)],
        [Start(0, 0), Right(10), Up(10), LineTo(0, 0), Close(name="missing")],
        [
            Start(0, 0),
            Right(10),
            ArcBy(through=(0, 5), end=(0, 10)),
            Left(10, radius=2),
            Close(),
        ],
        [Start(0, 0), ArcTo(through=(5, 0), end=(10, 0)), Up(10), Close()],
    ],
)
def test_invalid_path(elements):
    with pytest.raises(ForgeError):
        Path2D(elements)


def test_symbolic_coincident_closure_preserves_exact_parameter_identity():
    """Given: Distinct equal-valued declarations at coincident endpoints.
    When: Normalize the authored closed path.
    Then: Reject the inconsistent symbolic closure.
    """
    start = Parameter("x_mm", 0)
    end = Parameter("x_mm", 0)
    assert start.ir is not end.ir
    assert start.ir == end.ir
    with pytest.raises(ForgeError, match="Symbolic coincident endpoints"):
        Path2D(
            [
                Start(start, 0),
                LineTo(10, 0),
                LineTo(10, 10),
                LineTo(0, 10),
                LineTo(end, 0),
                Close(),
            ]
        )


def test_symbolic_explicit_closure_accepts_same_declaration():
    """Given: The exact same editable declaration at coincident endpoints.
    When: Normalize the authored closed path.
    Then: Preserve declaration identity and four segments.
    """
    x = Parameter("x_mm", 0)
    path = Path2D(
        [
            Start(x, 0),
            LineTo(10, 0),
            LineTo(10, 10),
            LineTo(0, 10),
            LineTo(x, 0),
            Close(),
        ]
    )
    contour = path.to_ir()
    assert contour.vertices[0].point[0] is x.ir
    assert len(contour.vertices) == len(contour.segments) == 4

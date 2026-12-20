"""Native shell adapter: neutral history, exact offsets and saved edits.

All model input is typed IR. This module owns native geometry and the shell
operation's persisted parameter behavior, not the public Python language.
"""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, Shape3DIR, ShellIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.ellipse import Ellipse2DIR
from cbpf.ir.scalar import LiteralIR
from cbpf.shared.geometry import Faces


def test_adapter_ellipse_shell_true_offset_and_saved_edits(
    native_case, native_session, native_query
):
    """Verify a true normal offset, not a smaller concentric ellipse.

    Given: An elliptical 60 x 40 mm profile, extruded 30 mm, wall 2 mm.
    When: The adapter builds, saves, reopens and edits the shell to 64 x 40,
          height 36 and wall 3.
    Then: All three observations have exact outer bounds, independent
          parallel-area volume, a normal ray at the inner wall and open ends.
    """
    output, command = native_case("shell_ellipse")
    major = ParameterIR("major_mm", LiteralIR(60), "mm")
    height = ParameterIR("height_mm", LiteralIR(30), "mm")
    wall = ParameterIR("wall_mm", LiteralIR(2), "mm")
    source = Shape3DIR(ExtrudeIR(Ellipse2DIR(major, 40), height), name="Oval")
    model = ModelIR(
        (Shape3DIR(ShellIR(source, wall, (Faces.TOP, Faces.BOTTOM)), name="Oval"),)
    )

    # Capture independent observations from the three required lifecycle phases.
    observations = []
    with native_session(output, command) as backend:
        backend.execute(model)
        observations.append(_observe_ellipse(backend, native_query, 30, 20, 30, 2))
        backend.save(output / "model.sc")
        (output / "preview.png").write_bytes(
            backend.screenshot(
                view="iso", width=640, height=480, grid=False, axes=False
            )
        )

    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        observations.append(_observe_ellipse(backend, native_query, 30, 20, 30, 2))
        for name, value in (("wall_mm", 3), ("major_mm", 64), ("height_mm", 36)):
            response = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == [], name
        observations.append(_observe_ellipse(backend, native_query, 32, 20, 36, 3))
        backend.save(output / "edited.sc")

    for phase, observed, dimensions in zip(
        ("build", "reopen", "edit"),
        observations,
        ((30, 20, 30, 2), (30, 20, 30, 2), (32, 20, 36, 3)),
        strict=True,
    ):
        a, b, height_mm, thickness = dimensions
        bodies, picks = observed
        (body,) = bodies
        expected, inner, _ = _ellipse_expectations(a, b, height_mm, thickness)
        assert body.closed and body.name == "Oval", phase
        assert body.minimum == pytest.approx((-a, -b, 0), abs=1e-4), phase
        assert body.maximum == pytest.approx((a, b, height_mm), abs=1e-4), phase
        assert body.volume_mm3 == pytest.approx(expected, rel=1e-5, abs=0.01), phase
        assert not picks.get("warnings"), phase
        assert picks["hits"][0]["point"] == pytest.approx(
            (*inner, height_mm / 2), abs=0.01
        ), phase
        assert picks["hits"][1] is None, phase


def _ellipse_expectations(a, b, height, wall):
    # Simpson quadrature of the ellipse circumference, then the parallel-area
    # formula below the minimum curvature radius: volume = (P*t - pi*t²)*h.
    count = 4096
    step = (math.pi / 2) / count
    values = [
        math.hypot(a * math.sin(i * step), b * math.cos(i * step))
        for i in range(count + 1)
    ]
    perimeter = (
        4
        * step
        / 3
        * (values[0] + values[-1] + 4 * sum(values[1:-1:2]) + 2 * sum(values[2:-1:2]))
    )
    expected = (perimeter * wall - math.pi * wall**2) * height
    root = math.sqrt(0.5)
    outer = (a * root, b * root)
    scale = math.hypot(root / a, root / b)
    normal = (root / a / scale, root / b / scale)
    inner = tuple(p - wall * n for p, n in zip(outer, normal, strict=True))
    return expected, inner, normal


def _observe_ellipse(backend, query, a, b, height, wall):
    # Observe the actual geometry; assertions remain in the test.
    _, inner, normal = _ellipse_expectations(a, b, height, wall)
    start = tuple(p - n for p, n in zip(inner, normal, strict=True))
    picks = query(
        backend,
        "view.pick",
        {
            "bodies": ["Oval"],
            "clouds": False,
            "rays": [
                {"origin": [*start, height / 2], "dir": [*normal, 0]},
                {"origin": [0, 0, -1], "dir": [0, 0, 1]},
            ],
        },
    )
    return backend.measure(), picks

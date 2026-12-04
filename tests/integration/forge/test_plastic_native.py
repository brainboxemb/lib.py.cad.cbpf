"""Production plastic feature parity on actual saved SolidCraft documents."""

import json
import math

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

_CASES = {
    "boss": (
        "Box(50, 40, 8, anchor=BOTTOM, name='Plate')",
        "Boss(d=10, h=size_mm, hole_d=3).at(0, 0, 8)",
        8,
        10,
        8,
    ),
    "lip": (
        "Box(50, 40, 20, anchor=BOTTOM, name='Plate').shell(3, open=Faces.TOP)",
        "Lip(width=2, height=size_mm).at(0, -18.5, 20)",
        3,
        4,
        20,
    ),
    "rest": (
        "Box(60, 60, 3, anchor=BOTTOM, name='Plate')",
        "Rest(width=10, height=size_mm, length=20, along=(1, 0, 0)).at(0, 0, 3)",
        4,
        5,
        3,
    ),
    "snap_fit": (
        "Box(40, 40, 4, anchor=BOTTOM, name='Plate')",
        "SnapFit(length=size_mm, thickness=1.5, width=6, catch_depth=1, "
        "catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)",
        15,
        18,
        4,
    ),
}


def _volume(kind, size):
    if kind == "boss":
        return 16000 + math.pi * (25 - 2.25) * size
    if kind == "lip":
        return 14568 + 328 * size
    if kind == "rest":
        return 10800 + 200 * size
    return 6400 + 9 * size + 9


def _verify(backend, kind, size, base):
    (body,) = backend.measure()
    assert body.name == "Plate" and body.closed
    assert body.maximum[2] == pytest.approx(base + size)
    assert body.volume_mm3 == pytest.approx(_volume(kind, size), abs=1e-4, rel=0)


@pytest.mark.parametrize("kind", list(_CASES))
def test_native_plastic_saved_edit(kind, native_case, native_session, native_query):
    """Given: A production plastic feature on a receiving body.
    When: Apply it natively, save, reopen and edit its dimension.
    Then: The receiver remains closed and matches the expected solid geometry.
    """
    receiver, feature, initial, edited, base = _CASES[kind]
    source = (
        "from forge import BOTTOM, Box, Boss, Faces, Lip, Rest, SnapFit\n"
        f"size_mm = {initial}\n"
        f"model = {receiver} + {feature}\n"
    )
    output, command = native_case(f"plastic_{kind}")
    forge = Forge()
    model = forge.load_model(source, filename=f"plastic_{kind}.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert result.created_bodies == ("Plate",)
            (operation,) = [
                c.to_dict()
                for c in backend.last_commands
                if c.to_dict()["command"] == f"plastic.{kind}"
            ]
            assert operation["params"]["body"] == "Plate"
            _verify(backend, kind, initial, base)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, kind, initial, base)
        edit = native_query(
            backend, "parameters.change", {"name": "size_mm", "expression": edited}
        )
        assert edit["errors"] == [], edit
        _verify(backend, kind, edited, base)
        backend.save(output / "edited.sc")

"""Native 3D primitive geometry, identity and editable placement proofs."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import Anchor, Axis, Box, Cone, Parameter, Torus, Vector
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    "case,volume,low,high",
    [
        ("cone", math.pi * 30 * 700 / 3, (-20, -20, -15), (20, 20, 15)),
        ("torus", 2 * math.pi**2 * 30 * 25, (-35, -35, -5), (35, 35, 5)),
    ],
)
def test_native_basic_3d_examples(case, volume, low, high):
    output, command = _runtime(case)
    folder = Path(__file__).resolve().parents[2] / "examples" / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        _verify(body, low, high, volume)
        assert [c.to_dict()["command"] for c in backend.last_commands] == [
            "solid." + case
        ]
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body)],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.parametrize("top", [0, 20, 40, 60])
def test_cone_native_axial_bounds(top):
    output, command = _runtime("cone_axial_" + str(top))
    shape = Cone(d=40, h=30, top_d=top, axis=Axis.X, anchor=Anchor.BOTTOM)
    r = max(20, top / 2)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        _verify(
            forge.measure()[0],
            (-15, -r, 0),
            (15, r, 2 * r),
            _frustum_volume(40, top, 30),
        )


def test_symbolic_diagonal_cone_reopen_edits():
    output, command = _runtime("cone_diagonal_edit")
    d = Parameter("d_mm", 40)
    h = Parameter("h_mm", 30)
    top = Parameter("top_mm", 20)
    axis = Vector(1, -2, 3)
    shape = Cone(d=d, h=h, top_d=top, axis=axis, anchor=Anchor.BOTTOM)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value, base, tip, height in (
            ("d_mm", 50, 50, 20, 30),
            ("top_mm", 80, 50, 80, 30),
            ("h_mm", 60, 50, 80, 60),
        ):
            edited = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert edited["errors"] == []
            span = []
            for u in axis.unit_vector():
                s = math.sqrt(1 - u**2)
                lo = min(-base / 2 * s, height * u - tip / 2 * s)
                hi = max(base / 2 * s, height * u + tip / 2 * s)
                span.append(hi - lo)
            x, y, z = span
            _verify(
                fresh.measure()[0],
                (-x / 2, -y / 2, 0),
                (x / 2, y / 2, z),
                _frustum_volume(base, tip, height),
            )
        assert set(_table(reopened)) == {"d_mm", "top_mm", "h_mm"}
        fresh.save(output / "edited.sc")


def test_torus_native_edits_and_rotation():
    output, command = _runtime("torus_edit")
    major = Parameter("major_mm", 30)
    minor = Parameter("minor_mm", 5)
    shape = Torus(major=major, minor=minor, anchor=Anchor.BOTTOM)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value, r, t in (
            ("major_mm", 40, 40, 5),
            ("minor_mm", 8, 40, 8),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            extent = r + t
            _verify(
                fresh.measure()[0],
                (-extent, -extent, 0),
                (extent, extent, 2 * t),
                2 * math.pi**2 * r * t**2,
            )
        assert set(_table(reopened)) == {"major_mm", "minor_mm"}
    output, command = _runtime("torus_rotate")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        shape = Torus(major=30, minor=5).rotate(x=90).move(z=10)
        forge.execute(ModelIR((shape.to_ir(),)))
        _verify(
            forge.measure()[0],
            (-35, -5, -25),
            (35, 5, 45),
            2 * math.pi**2 * 30 * 25,
        )


@pytest.mark.parametrize("kind", ["cone", "torus"])
def test_native_primitive_cut(kind):
    output, command = _runtime(kind + "_cut")
    stock = Box(100, 100, 100, name="Stock")
    if kind == "cone":
        tool = Cone(d=40, h=30, top_d=20)
        removed = _frustum_volume(40, 20, 30)
    else:
        tool = Torus(major=30, minor=5)
        removed = 2 * math.pi**2 * 30 * 25
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR(((stock - tool).to_ir(),)))
        _verify(
            forge.measure()[0],
            (-50, -50, -50),
            (50, 50, 50),
            100**3 - removed,
        )
        native = backend.last_commands[-1].to_dict()
        assert native["command"] == "solid." + kind
        assert native["params"]["operation"] == "cut"
        assert native["params"]["targets"] == ["Stock"]


@pytest.mark.parametrize("kind", ["cone", "torus"])
@pytest.mark.parametrize("operation", ["join", "intersect"])
def test_contained_native_primitive_boolean(kind, operation):
    output, command = _runtime(f"{kind}_{operation}")
    stock = Box(100, 100, 100, name="Stock")
    if kind == "cone":
        tool = Cone(d=40, h=30, top_d=20)
        volume = _frustum_volume(40, 20, 30)
        low, high = (-20, -20, -15), (20, 20, 15)
    else:
        tool = Torus(major=30, minor=5)
        volume = 2 * math.pi**2 * 30 * 25
        low, high = (-35, -35, -5), (35, 35, 5)
    shape = stock + tool if operation == "join" else stock & tool
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        (body,) = forge.measure()
        if operation == "join":
            _verify(body, (-50, -50, -50), (50, 50, 50), 100**3)
        else:
            _verify(body, low, high, volume)
        native = backend.last_commands[-1].to_dict()
        assert native["command"] == "solid." + kind
        assert native["params"]["operation"] == operation
        assert native["params"]["targets"] == ["Stock"]


@pytest.mark.parametrize("kind", ["cone", "torus"])
def test_native_primitive_copy_and_component(kind):
    output, command = _runtime(kind + "_component_copy")
    primitive = (
        "Cone(d=40, h=30, top_d=20, name='Source')"
        if kind == "cone"
        else "Torus(major=30, minor=5, name='Source')"
    )
    forge = Forge()
    model = forge.load_model(
        "from forge import Component, Cone, Torus\n"
        "with Component('Part'):\n"
        f"    source = {primitive}\n"
        "    source.copy(name='Copy').move(x=100)\n"
    )
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (part,) = result.created_components
        assert set(part.bodies) == {"Source", "Copy"}
        left, right = sorted(forge.measure(), key=lambda item: item.minimum)
        assert left.closed and right.closed
        volume = (
            _frustum_volume(40, 20, 30)
            if kind == "cone"
            else 2 * math.pi**2 * 30 * 25
        )
        assert left.volume_mm3 == pytest.approx(volume)
        assert right.volume_mm3 == pytest.approx(volume)
        assert right.minimum == pytest.approx(
            (left.minimum[0] + 100, left.minimum[1], left.minimum[2])
        )
        assert right.maximum == pytest.approx(
            (left.maximum[0] + 100, left.maximum[1], left.maximum[2])
        )
        native = [c.to_dict()["command"] for c in backend.last_commands]
        assert native.count("solid." + kind) == 1
        forge.save(output / "model.sc")


@pytest.mark.parametrize("kind", ["cone", "torus"])
@pytest.mark.parametrize("operation", ["mirror", "pattern"])
def test_native_primitive_mirror_and_pattern(kind, operation):
    from forge import Plane

    output, command = _runtime(f"{kind}_{operation}")
    if kind == "cone":
        seed = Cone(d=40, h=30, top_d=20).move(x=50)
        volume, radius, height = _frustum_volume(40, 20, 30), 20, 15
    else:
        seed = Torus(major=30, minor=5).move(x=50)
        volume, radius, height = 2 * math.pi**2 * 30 * 25, 35, 5
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    shape = (
        seed.mirror(Plane.YZ)
        if operation == "mirror"
        else seed.linear_pattern(count=3, spacing=100, direction=Axis.X)
    )
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        bodies = sorted(forge.measure(), key=lambda body: body.minimum)
        centers = [-50] if operation == "mirror" else [50, 150, 250]
        assert len(bodies) == len(centers)
        for body, x in zip(bodies, centers, strict=True):
            _verify(
                body,
                (x - radius, -radius, -height),
                (x + radius, radius, height),
                volume,
            )


def _frustum_volume(d, top, h):
    return math.pi * h * (d**2 + d * top + top**2) / 12


def _verify(body, low, high, volume):
    assert body.closed
    assert body.minimum == pytest.approx(low, abs=1e-6)
    assert body.maximum == pytest.approx(high, abs=1e-6)
    assert body.volume_mm3 == pytest.approx(volume)

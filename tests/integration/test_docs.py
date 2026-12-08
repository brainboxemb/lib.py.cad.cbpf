import json
import os
from pathlib import Path


def test_public_api_and_qualified_evidence() -> None:
    docs = Path(os.environ["FORGE_EVIDENCE"]) / "docs"
    data = json.loads((docs / "modeling.json").read_text(encoding="utf-8"))
    expected = (
        (Path(__file__).parent / "fixtures" / "modeling-operation-ids.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )
    assert [item["id"] for item in data["operations"]] == expected
    for item in data["operations"]:
        assert item["support"]["Frontend"] == "available"
        assert item["support"]["Stub"] in {"simulated", "not verified"}
        assert item["support"]["SolidCraft"] in {"observed", "not verified"}
        for path in item["evidence"].values():
            assert (docs / path).is_file()
    reference = (docs / "modeling.md").read_text(encoding="utf-8")
    assert "sketch.linear_pattern(" in reference
    assert "sketch.rectangular_pattern(" in reference
    assert "shape.move(x=0, y=0, z=0)" in reference
    assert "shape.rotate(axis, angle)" in reference
    assert "shape.rotate(*, x=0, y=0, z=0)" in reference
    assert "rotate(Axis.Z, 90)" in reference
    cheatsheet = (docs / "cheatsheet.md").read_text(encoding="utf-8")
    assert "shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)" in cheatsheet
    assert "Box(length, width, height, *, anchor=Anchor.CENTER, name=None)" in reference
    assert (
        "TaperedBox(length, width, height, *, from_z, inset, "
        "anchor=Anchor.CENTER, name=None)" in reference
    )
    assert (
        "Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)"
        in reference
    )
    assert "Vector(1, 1, 0)" in reference
    assert (
        "Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)"
        in reference
    )
    assert "Circle2D(*, d=None, r=None)" in reference
    assert (
        "Cone(*, d=None, r=None, h, top_d=None, top_r=None, "
        "axis=Axis.Z, anchor=Anchor.CENTER, name=None)" in reference
    )
    assert "shape.at(x=0, y=0, z=0, *, anchor=None)" in reference
    assert "shape.attach(target, child)" in reference
    assert "shape.align(target, child)" in reference
    assert "shape.on(target, *, x=0, y=0)" in reference
    assert {item["name"] for item in data["geometry_types"]} == {
        "Anchor",
        "AnchorFrame",
        "Axis",
        "AxisLine",
        "ConstructionPlane",
        "Direction",
        "Faces",
        "Edges",
        "Plane",
        "Reference",
        "Vector",
    }
    assert "profile.extrude(distance, *, dir=None, name=None, taper_deg=0)" in reference
    assert (
        "sketch.extrude(distance=None, *, through_all=False, dir=None, "
        "name=None, profiles=None, taper_deg=0)" in reference
    )
    assert "entity.move(x=0, y=0)" in reference
    assert "shape.face(selector)" in reference
    assert "shape.set(**changes)" in reference
    assert "shape.feature_suppress_when(source, parameter, *, below)" in reference
    assert "shape.copy(*, name=None)" in reference
    assert "shape.rename(name)" in reference
    assert "shape.with_material(name, *, density_g_cm3, color=None)" in reference
    assert "shape.with_appearance(color)" in reference
    assert "shape.name" in reference
    assert "shape.name()" not in reference
    assert "Parameter(name, value, *, unit=None)" in reference
    assert "half(value)" in reference
    assert "midpoint(a, b)" in reference
    assert "num(value)" in reference
    assert "pv(value)" not in reference
    assert "cadmath.min(*values)" in reference
    assert "cadmath.round(value)" in reference
    for item in data["operations"]:
        if item["id"].startswith("cadmath."):
            assert item["support"]["SolidCraft"] == "observed"
    inventory = json.loads((docs / "api.json").read_text(encoding="utf-8"))
    module = next(
        item for item in inventory["symbols"] if item["symbol"] == "cbpf.cadmath"
    )
    assert {item["name"] for item in module["members"]} == {
        "min",
        "max",
        "sqrt",
        "abs",
        "round",
        "floor",
        "atan",
    }
    for item in data["operations"]:
        if item["id"].startswith("parameters."):
            assert item["support"]["SolidCraft"] == "observed"
            if item["id"] in {
                "parameters.grow",
                "parameters.shrink",
                "parameters.compensation",
            }:
                assert item["support"]["Stub"] == "not verified"
            else:
                assert item["support"]["Stub"] == "simulated"
    for item in data["operations"]:
        if item["id"] in {
            "primitives3d.hole",
            "primitives3d.hole-at",
            "primitives3d.hole-on",
            "primitives3d.counterbore-hole",
            "primitives3d.countersink-hole",
            "primitives3d.threaded-hole",
        }:
            assert item["support"]["SolidCraft"] == "observed"
    assert "profile.segment_names()" not in reference
    assert "profile.vertex_names()" not in reference
    assert "RoundedRectangle2D(length, width, *, radius)" in reference
    assert "Ellipse2D(length, width)" in reference
    for item in data["operations"]:
        if item["id"] in {
            "primitives2d.slot-arc-center",
            "primitives2d.slot-arc-three-point",
            "primitives2d.slot-center-point",
            "primitives2d.slot-center-to-center",
            "primitives2d.slot-overall",
            "primitives3d.cone",
            "primitives3d.torus",
            "primitives3d.tapered-box",
            "primitives2d.rounded-rectangle",
            "primitives2d.ellipse",
            "primitives2d.regular-polygon",
        }:
            assert item["support"]["SolidCraft"] == "observed"
    assert "BooleanIR" not in reference
    assert "component(cls=None, *, name=None)" in reference
    assert "component.copy(*, name=None)" in reference
    assert "occurrence.copy(*, name=None)" in reference

    for item in data["operations"]:
        if item["id"] in {
            "components.show-assembled",
            "components.show-exploded",
            "components.with-exploded-view",
        }:
            assert item["support"]["SolidCraft"] == "observed"

    geometry = {item["name"]: item for item in data["geometry_types"]}
    assert [item["name"] for item in geometry["Plane"]["values"]] == ["XY", "XZ", "YZ"]
    cardinals = {"TOP", "BOTTOM", "LEFT", "RIGHT", "FRONT", "BACK"}
    expected_faces = cardinals | {
        f"{role}_{face}" for role in ("INNER", "OUTER", "RIM") for face in cardinals
    }
    assert {item["name"] for item in geometry["Faces"]["values"]} == expected_faces
    anchor = {item["name"]: item for item in geometry["Anchor"]["values"]}
    assert len(anchor) == 29
    assert anchor["UP"]["alias_of"] == "TOP"
    assert anchor["DOWN"]["value"] == anchor["BOTTOM"]["value"]
    assert all(item["description"] for item in anchor.values())

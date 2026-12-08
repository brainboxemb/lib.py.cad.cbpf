import json
import os
from pathlib import Path


def test_public_api_and_qualified_evidence() -> None:
    docs = Path(os.environ["FORGE_EVIDENCE"]) / "docs"
    data = json.loads((docs / "modeling.json").read_text(encoding="utf-8"))
    assert [item["id"] for item in data["operations"]] == [
        "primitives2d.arc-by",
        "primitives2d.arc-to",
        "primitives2d.circle",
        "primitives2d.close",
        "primitives2d.down",
        "primitives2d.ellipse",
        "primitives2d.left",
        "primitives2d.line-by",
        "primitives2d.line-to",
        "primitives2d.path",
        "primitives2d.polygon",
        "primitives2d.rectangle",
        "primitives2d.regular-polygon",
        "primitives2d.right",
        "primitives2d.rounded-rectangle",
        "primitives2d.slot-arc-center",
        "primitives2d.slot-arc-three-point",
        "primitives2d.slot-center-point",
        "primitives2d.slot-center-to-center",
        "primitives2d.slot-overall",
        "primitives2d.start",
        "primitives2d.text",
        "primitives2d.up",
        "shape2d.copy",
        "shape2d.mirror",
        "shape2d.named-geometry.segments",
        "shape2d.named-geometry.vertices",
        "primitives3d.box",
        "primitives3d.cone",
        "primitives3d.counterbore-hole",
        "primitives3d.countersink-hole",
        "primitives3d.cylinder",
        "primitives3d.hole",
        "primitives3d.hole-at",
        "primitives3d.hole-compose",
        "primitives3d.hole-copy",
        "primitives3d.hole-move",
        "primitives3d.hole-on",
        "primitives3d.hole-placed-at",
        "primitives3d.hole-rotate",
        "primitives3d.oval-tube",
        "primitives3d.rect-tube",
        "primitives3d.sphere",
        "primitives3d.tapered-box",
        "primitives3d.threaded-hole",
        "primitives3d.torus",
        "primitives3d.tube",
        "sketch.chain",
        "sketch.chain-finish",
        "sketch.chain-line-to",
        "sketch.chain-tangent-arc-to",
        "sketch.circular-pattern",
        "sketch.exclude",
        "sketch.line",
        "sketch.linear-pattern",
        "sketch.mirror",
        "sketch.rectangular-pattern",
        "sketch.select",
        "sketch.sketch",
        "components.align-component",
        "components.align-occurrence",
        "components.assembly",
        "components.assembly-decorator",
        "components.at-component",
        "components.at-occurrence",
        "components.attach-component",
        "components.attach-occurrence",
        "components.child-component",
        "components.child-occurrence",
        "components.child-reference",
        "components.component",
        "components.compose",
        "components.configure",
        "components.copy",
        "components.copy-occurrence",
        "components.datum-child",
        "components.datum-component",
        "components.datum-occurrence",
        "components.decorator",
        "components.drawing-dimension",
        "components.drawing-faces",
        "components.drawing-linear",
        "components.drawing-note",
        "components.drawing-radial",
        "components.drawing-revision",
        "components.drawing-view",
        "components.feature-component",
        "components.feature-occurrence",
        "components.feature-reference",
        "components.material",
        "components.move-component",
        "components.move-occurrence",
        "components.on-component",
        "components.on-occurrence",
        "components.rotate-component",
        "components.rotate-occurrence",
        "components.set",
        "components.show-assembled",
        "components.show-exploded",
        "components.with-appearance",
        "components.with-drawing",
        "components.with-exploded-view",
        "components.with-material",
        "features.boss",
        "features.chamfer",
        "features.contour-flange",
        "features.extrude",
        "features.extrude-sketch",
        "features.feature",
        "features.fillet",
        "features.flange",
        "features.fold",
        "features.hem",
        "features.lip",
        "features.loft",
        "features.path-flange",
        "features.perforate",
        "features.plastic-at",
        "features.plastic-on",
        "features.rest",
        "features.revolve",
        "features.shape-circular-pattern",
        "features.shape-linear-pattern",
        "features.shape-path-pattern",
        "features.shape-rectangular-pattern",
        "features.sheet-metal",
        "features.shell",
        "features.snap-fit",
        "transformations.align",
        "transformations.at",
        "transformations.attach",
        "transformations.mirror",
        "transformations.move",
        "transformations.move2d",
        "transformations.on",
        "transformations.rotate",
        "body.configure",
        "body.copy",
        "body.face",
        "body.feature-suppress-when",
        "body.name",
        "body.rename",
        "body.segments",
        "body.set",
        "body.vertices",
        "body.with-appearance",
        "body.with-material",
        "booleans.add",
        "booleans.cut",
        "booleans.cut2d",
        "booleans.intersect",
        "booleans.intersect2d",
        "booleans.union",
        "booleans.union2d",
        "parameters.half",
        "parameters.midpoint",
        "parameters.num",
        "parameters.parameter",
        "cadmath.abs",
        "cadmath.atan",
        "cadmath.floor",
        "cadmath.max",
        "cadmath.min",
        "cadmath.round",
        "cadmath.sqrt",
    ]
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

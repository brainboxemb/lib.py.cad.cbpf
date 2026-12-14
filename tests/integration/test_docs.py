import json
import os
from pathlib import Path


def test_public_api_and_qualified_evidence() -> None:
    docs = Path(os.environ["FORGE_EVIDENCE"]) / "docs"
    data = json.loads((docs / "modeling.json").read_text(encoding="utf-8"))
    for item in data["operations"]:
        assert item["support"]["Stub"] in {"simulated", "not verified"}
        assert item["support"]["SolidCraft"] in {"observed", "not verified"}
        for path in item["evidence"].values():
            assert (docs / path).is_file()
    for item in data["operations"]:
        if item["id"].startswith("cadmath."):
            assert item["support"]["SolidCraft"] == "observed"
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

    for item in data["operations"]:
        if item["id"] in {
            "components.show-assembled",
            "components.show-exploded",
            "components.with-exploded-view",
        }:
            assert item["support"]["SolidCraft"] == "observed"

    for item in data["operations"]:
        if item["id"] == "booleans.joint_cut":
            assert item["support"]["SolidCraft"] == "observed"
            assert item["support"]["Stub"] == "not verified"

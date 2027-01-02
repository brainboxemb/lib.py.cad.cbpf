"""Compare SolidCraft measurement with an independent STEP integration."""
import json
from pathlib import Path
import cadquery as cq
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps

root = Path("diagnostic-output")
expected = 1251673.9786191923
rows = []
for path in sorted(root.glob("*/model.step")):
    imported = cq.importers.importStep(str(path))
    solids = imported.solids().vals()
    row = {"file": str(path), "solid_count": len(solids), "reference": expected}
    assert len(solids) == 1
    solid = solids[0]
    row["valid"] = solid.isValid()
    row["default_volume"] = solid.Volume()
    for tolerance in (1e-5, 1e-7, 1e-9):
        props = GProp_GProps()
        error = BRepGProp.VolumeProperties_s(solid.wrapped, props, tolerance, True, False)
        row[str(tolerance)] = {"volume": props.Mass(), "integration_error": error, "difference": props.Mass()-expected}
    rows.append(row)
    print("STEP_VOLUME", json.dumps(row), flush=True)
(root / "step-volumes.json").write_text(json.dumps(rows, indent=2))
assert rows, "No STEP export was available."

# Step0070 — Face-relative holes on independent signed XY extrusions

Change 0093, #287. Adds native local TOP/BOTTOM support for an independent
sketch extrusion without modifying the public Hole API or neutral IR.
Actual native cap and attached sketch determine the entry and inward direction.
See the design log and tests for scope and proof. Candidate pending S69
acceptance, rebase and full qualification; not a consumer pin.

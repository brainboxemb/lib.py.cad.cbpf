# Change Request 0474 — Assembly compatibility

[S0191](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1191) ·
Correction of existing public behavior; no signature changes.

## Purpose

The catalog's adjustable Bathroom Gap Shelf and Simple MFT assemblies
fail on SolidCraft 0.77.0. The former cuts a tray groove and repeats the
applied cut using Shape3D.linear_pattern; the latter creates a sheet blank
with Sketch.sheet_metal in a rail component. Both report changes to
previously created bodies outside the component being modeled.
The actual material and placement effects must be measured, not inferred
from the body-change list.

Baseline: accepted S0190 DEV at `8fcc1af13ba5458fa1b9abf5d04fd900d088e1f3`, runtime 0.77.0,
Docker v0.3.20. Preserve all earlier snapshots and existing acceptance
criteria. Existing catalog sources require no migration.

## Design and impact

AssemblyExecutor realizes each component definition and its placements;
SolidExecutor binds commands to the exact local receiver and tracks live
and completed body names. results.validate_transition checks the command
effects before updating that ledger. Component ownership is verified by
the existing component.list observations for fixed-participant operations.
No neutral IR or frontend change is intended. Do not ignore arbitrary
changed bodies or infer that a body is unchanged from its name alone.

First use direct SolidCraft commands with an earlier nested assembly,
linked occurrences and parameter-driven placement, measuring the geometry
and occurrence identities before and after the groove pattern and sheet
base. Compare nominal, edit and reopened states. If a changed-body reply
is misleading, establish the exact reporting rule and a reliable way to
prove no unintended effect. Prefer a correction of the actual SolidCraft
defect where needed. If a CBPF interpretation correction is justified,
reuse the existing execution and result-validation owners and preserve
the strict checks for created, removed, changed and owned bodies. No
catalog-specific exception, new geometry whitelist, alternative modeling
sequence or generic acceptance of additional changes.

## Acceptance

- Minimal independent reproduction for both operations, including a
  preceding nested assembly and saved parameter-driven placements.
- Add equivalent neutral-IR adapter tests; verify independent geometry,
  complete body inventory, component membership and occurrence poses
  before/after parameter edits and save/reopen.
- Negative tests preserve rejection of incorrect body effects.
- Both original catalog targets build and pass their existing tests on
  the accepted candidate. Run the full catalog for dependency acceptance.
- Full primary and Extended verification, exact DEV merge, archive and
  completion review. MitCAD and existing public API remain unchanged.

The drawing title-block and clevis group mirror issues are separate.
No MAIN promotion or release is requested by this correction.

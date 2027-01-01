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


## Diagnostic evidence and implementation decision

Catalog diagnostic #687 repeated both failures on accepted S0190 without
changing either model. Runs 53132594450 and 53132871924 measured the
document immediately before and after the failing operation. The shelf's
Bolt, Sleeve, Washer and Locknut retained exactly the same full measurement
records, component membership, occurrence transforms and feature histories;
only the tray acquired feature 114. The MFT's Box and Body1 likewise
retained their records and histories; feature 28 created Body2 only.

SolidCraft v0.77.0's `feature_reply` in
`crates/engine/src/cmd/features.rs` compares body records across evaluations
when creating a feature; an equal rebuilt record may be reported changed.
Its `model.body_features` implementation attributes changes within one
evaluation. The observed histories independently exclude the reported
foreign changes. The first six small direct probes also passed; their
simpler preceding histories did not reproduce the catalog rejection.

Limit reconciliation to applied rectangular patterns and sheet base
creation inside a component after other definitions have completed.
Observe before the operation and confirm after only when the reply reports
a completed body as changed. Require the exact component/body inventory,
unchanged poses, identical full measurements and feature histories for
unrelated bodies, and attribution of the new feature to the local result.
Keep the original response in the session trace; pass a corrected copy to
the existing strict validator. Reject missing or contradictory observations,
foreign creation/removal, and unexpected local effects. No public API or
model changes.

The independent historical 0.57.0 wire fixture remains unchanged. The
observed assembly regressions begin at 0.74.0, so known earlier MCP
servers retain their original strict response validation without additional
observation calls. The runtime version comes from the actual MCP
initialize reply, not the package version or fixture identity. Unknown and
embedded runtimes still require complete observations before reconciliation.

The unchanged catalog models passed full verification on production-code
candidate 785566ab4b68a83b58d277e571eec69837e2a333 in run 53133688264:
three shelf parameter edits and reopens, and five Simple MFT model-specific
assembly edits. Complete S0191 verification remains required.


## Superseding decision — SolidCraft 0.79.0

The exact main-built Docker v0.3.21 candidate was tested with accepted S0190,
without the correction above. Catalog run 53137332011 reproduces both original
errors. The new timeline.inspect effects (upstream #33876) agree with the
previous measured feature histories: pattern 114 changes only Body22; sheet
base 28 creates only Body2. The creating command replies still report the
same extra earlier bodies. Reported upstream as SolidCraft #46242.

Replace the earlier pre/post measurement and history reconciliation with a
read of the exact evaluated feature only when the two known operations report
completed bodies changed. Verify its identity, name, component, evaluated
status, full creation/removal lists and local changes. Permit only omissions
from the changed list of already completed foreign bodies. Verify the complete
body inventory and observed local ownership, then use the existing strict
transition checks. No change to session initialization, no version-specific
wire adapter, no additional queries on successful ordinary operations, no
inferred geometry equivalence from matching volume or bounds. Missing or
contradictory timeline data fails closed. Retain the prior 0.77 solution and
its evidence in Git history, but do not merge it.

The intended runtime for S0191 is now SolidCraft 0.79.0. Test the production
code candidate in the catalog before accepting the released runtime pin and
running the full library and catalog checks.

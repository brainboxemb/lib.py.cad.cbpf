# Change 0397 — S137 positioned sketch revolution

Issue #840; consumer catalog #331 / Corner Bracket. Maintainer approval to
prioritize this consumer as S137 on 2026-12-10. Baseline DEV bc3064d9;
accepted S136 snapshot 889dc2fc. The API reader PR #846 remains separate;
coordinate its overlapping revolve and sketch prose on integration.
Architecture PR #897 also edits ci.yml; synchronize with accepted DEV before
Ready. Do not edit the catalog, production Forge or frozen snapshots.

## Public behavior and design impact

A principal Axis in a reusable positioned sketch frame (Plane.move/rotate)
or an explicit Sketch origin/rotation denotes the positive owner-local
Cartesian direction through the sketch's authored origin. Axis is not
reinterpreted as a local 2D coordinate index: Axis.Z remains Z for Plane.XZ.
For the Corner Bracket, Plane.XZ translated to the first seat uses Axis.Z;
the same section on Plane.XZ rotated about Y by -90 degrees uses Axis.X.
The source supplies the origin, including its length expressions, once.

Preserve standard-plane Axis and explicit AxisLine semantics and the legacy
offset-only sketch requirement for an explicitly matching AxisLine. Explicit
AxisLine still denotes an owner-local line, including eccentric or oblique
lines. Require proof of coplanarity in neutral IR. Initially allow fixed
rotations and symbolic translations; do not infer coplanarity from the
current value of an editable rotation. Reject unsupported symbolic rotation
and attached/support-face sketches, open chains, text, multiple profiles and
sketch patterns. A future extension may admit provably invariant directions
under editable rotations. No public signature or IR serialization change.

Reuse SketchIR.standard_origin and standard_basis, the existing projection
helper and AxisLineIR. Preserve structural equality for symbolic normal
coordinates; reject expressions whose equality is not established. The
existing SolidCraft translator already passes symbolic axis coordinates
and the existing sketch executor creates construction-plane dependencies.
Check whether SolidCraft retains the axis association through saved edits.
Do not add a cutter body, extra combine or new construction command to
work around a failed direct revolve.

## Production comparison

Pinned SCPF 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9:
cadlib/src/scpf/frontend/sketch.py, ir/normalizers/operations.py and
models/shifted-axis-revolve/scpf/model.py. Production supports one unrotated
closed sketch, explicit matching AxisLine for offsets, partial/symmetric
sweep, and direct cut. Positioned/rotated sketch revolution is an extension
in CBPF, not established parity. Preserve those existing contracts;
no new collection-pattern or configuration behavior is included.

## Ordered work and acceptance

1. Confirm baseline and issue ownership; advance ci.yml on the S137 branch
   only. Update the active design log and authoritative plan.
2. Update the existing revolve specifications/API and sketch limits.
   Implement principal-axis origin resolution and neutral coplanarity.
3. Add source tests for translated and rotated frames, symbolic station
   coordinates, explicit eccentric/oblique lines, invalid direction and
   unmatched symbolic coordinates. Preserve existing legacy tests.
4. Qualify two independent orthogonal cut/pattern examples with analytic
   cylinder volumes, measured positions and one direct revolve and pattern
   each; require zero separate combine commands. Save/reopen and edit
   station/lateral parameters; retain geometry and command evidence.
5. Exact-head static, unit, source and SolidCraft qualification; inspect
   observed evidence, then authorized policy integration, permanent
   qualification and immutable S137 archive. Catalog migration is a
   separate consumer acceptance, including all three variants, 41 edits,
   three edited reopens, STEP comparison and both LED display consumers.
   Do not claim these passed on a minimal library example.

No new behavior is qualified yet.

## Qualification feedback

The first draft gate 48573420843 stopped on one Ruff formatting difference.
Run 48573575635 exposed the incomplete example test docstring and the explicit
architecture import allowlist; both were corrected without weakening checks.
Run 48574950913 passed affected verification, documentation and build modules
but found the S92 negative test still expected a coplanar revolution on a
translated XY plane to fail. S137 intentionally supports that case. Preserve
the test ID and its ten parameter combinations, choosing the noncoplanar
Axis.Z for the translated XY case and retaining the oblique Axis.X rejection.
Align the existing sketch-frame specification and verification wording.
The new positive tests retain exact origin and direction assertions.

## First complete Ready qualification

Run 48575825408, head 1da93373, base 0f5cc57e, tested merge
fa255751, completed successfully on 2026-12-10. Static and API checks,
1397 unit tests, 474 source integration tests, 516 tooling tests and
547 SolidCraft cases passed. The positioned cylinder and both
orthogonal direct cut/pattern saved-edit cases passed. The backend
phase took 155.7 seconds with four workers. Artifact 16419691894
contains exact qualification evidence.

DEV subsequently advanced to 6327d985 through PR #899 (guide relocation
and related projection/source tests). The complete diffs are disjoint.
Synchronize onto that accepted base without modifying the S137 feature
or tests; qualify the exact new combined tree before owner integration.
No accepted S137 snapshot or consumer acceptance is claimed yet.

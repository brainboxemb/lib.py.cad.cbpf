# Step0126 — Parametric dimensional compensation for joiners

Change 0318 / #638 / #598. Approved 2026-12-08. Baseline S125 stable/dev
20b2909086ba56a103bfe82b9af16d69975cf00c; immutable f18d8963. Production
Forge comparison pinned to 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Prior parity inventory remains applicable; compensation is an additive
CBPF authoring extension, no existing contract replaced. Verify production
inventory before final review; do not claim new production parity.

Reuse existing Scalar/Expression and cadmath min/max; no backend-specific
frontend, new IR, hidden input parameter or kernel offset. Explicit
functional clearance, manufacturing compensation and tolerance separated.
Signed corrections, literal bounded immutable policy, explicit scalar
correction, faces 1 or 2. Existing geometric dimension validity remains
the geometry owner's contract. No automatic adjustment of mating parts.
Dovetail normal clearance example is limited to straight symmetric flanks;
generic offset and selective edges remain #598/#304, automatic pattern
suppression #626 deferred. No physical print calibration claimed.

Status: initial scalar candidate and independent unit/API contracts authored;
source-only qualification pending. Native witnesses, joiner examples, coupon
and permanent S126 acceptance remain pending.

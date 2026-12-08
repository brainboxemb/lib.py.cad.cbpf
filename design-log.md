# Step0126 — Parametric compensation and reusable component properties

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

Maintainer scope amendment: include ComponentProperties and factory
with_properties/with_compensation in S126, retaining existing material and
appearance methods. Use grow/shrink as proposed final scalar names. See
Change 0318 for lifecycle, opt-in and instance identity design constraints.
No automatic geometry change, global state, or new public joiner primitives.

Status: accepted on DEV by #674 at 3526f7fe after I001 integration.
Exact ready qualification 48061379248 passed; permanent primary and archive
48062505850 passed, immutable snapshot e6006399 verified. See the
[completion review](docs/dhf/history/reviews/step0126-compensation.md).
MAIN promotion and consumer adoption remain separate.

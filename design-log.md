# Step0101 — M2 backend operation ownership

Status: candidate. [Change 0210](docs/dhf/changes/0210-backend-operation-ownership.md), #506 / #507; original architecture audit #477 reconciliation f65c61cf. Maintainer approved continuation after S100. Accepted baseline a9668ebd, permanent 47557561044 and snapshot/step0100 b17d4678.

## Production comparison and preserved contracts

Pinned production Forge source 538faa7e, cadlib/src/scpf/frontend/shape.py:81–92 (Boolean operators), 135 (move), 423–447 (edge modifiers), 568–625 (pattern methods); production v0.27.0 1d9881646, cadlib/src/scpf/assembly.py, supplies the earlier assembly/copy comparison. Existing DEV S100 is the actual preservation oracle: no public API or neutral IR changes, no changed native capability or new production parity claim. Retain all established applied operation identity, exact feature span, shell lineage, material/appearance, fresh instance and copied pose semantics. Native Boss pattern and other unqualified selectors stay unsupported; #494 telemetry remains independent. No production Forge modifications.

## Accepted design direction within candidate

ShapeTranslator retains one owner-local dependency/copy scheduler, primitive selection, exact attachment and metadata binding. Native pattern, modifier, transform, Boolean and standalone sketch-feature argument construction belongs to cohesive adapter modules. Immutable plan values preserve exact aliases; PlanContext refers only to the same coordinator state. One direct family dispatch is sufficient; do not introduce a second registration framework or a speculative PlannedResult wrapper for existing integer indices. Replace the two duplicate 13-type composite exclusions with positive direct primitive/attachment/alignment eligibility over the validated ShapeIR union; the registered translator still rejects unavailable capabilities. Consolidate the three repeated post-sketch-feature move branches.

Results owner validates standard immutable body lists, exact operation effects and optional owner-check requirement. The executor alone performs native commands and demanded observations, preserves valid query order, and atomically records body and observed feature identity through neutral BodyExecution. Stage feature/configuration/suppression and shell/operation face observations until successful validation. Preserve legacy pattern feature-ID domain, exact native rename/copy/mirror behavior, observed component membership, feature evidence order and multiplicity. No native rollback claim. Legacy staged feature API retained for Mitcad; its behavior unchanged.

## Responsibility and verification

Central shape.py 1412 -> 644 lines; backend.py 2034 -> 1882. New family/context and response modules add explicit ownership and documentation; combined nine touched adapter files total 3795 lines vs original two 3446, so this is not claimed as a net LOC reduction. Existing scripted fixtures and public tests unchanged. Current source-only checkpoints include exact mirror typed plan, response matrix and atomic ledger rejection; final native qualification and permanent archive remain required. M3 frame/scalar ownership and M4 residual cleanup remain separate. Existing sketch execution preparation stays in backend; no unrelated broad rewrite or Pages changes.

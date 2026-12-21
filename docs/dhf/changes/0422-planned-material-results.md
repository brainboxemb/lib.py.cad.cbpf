# Change 0422 — Planned material result semantics (S154)

Refs #997, #947, design review #948 section 13. Maintainer direction
2026-12-12: park the specific #975 consumer issue and resume the general
modeling program at S154. Internal implementation only. Baseline DEV
d6600a67f06ce5aa3d048325ffa9e60241391fc2; previous S153 accepted
snapshot 3ddd986a, subsequent Change 0420 permanent and Extended green.

## Objective and limits

Make the existing distinction between a single body result, terminal
lettering, terminal body pattern, variable material result and removal
explicit in PlannedCommand. Derive the role from the command and existing
extrusion metadata; no new runtime state, body registry or serialization.
A terminal set remains terminal even when its observed cardinality is one.
Direct primitive Boolean operations and Combine retain their variable
response domain. Keep scalar binding and all current response validation,
ownership, presentation, dependency and surviving-root checks unchanged.
Use the role for the existing terminal dependency decisions, preserving
their error messages and ordering. No kernel-like geometry calculations.

Public API, neutral IR, modeling behavior, wire commands, dependency pins
and compatibility unchanged. No migration. Pinned production SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 uses scalar Shape operands
and applied feature selectors. This checkpoint does not expose a body-set
operator or change that public contract. #483 remains a subsequent
reviewed implementation; its measured applied alternative does not
establish generic set consumption or disjoint join policy.

## Ordered work and acceptance

1. Add derived planned roles, with explicit distinction between
   primitive creation and primitive application, and Combine/removal.
2. Use roles in the existing scalar dependency guards only; retain
   independent text root checks and presentation ordering.
3. Source-only test matrix: primitive, ordinary extrusion, lettering,
   count-one and count-three whole-body pattern, applied repeat, copies,
   mirrors, removal and variable results. Exact existing refusal and
   command plans retained. No extra CAD query or runtime check.
4. Full Ready checks at exact source; owner-policy merge, permanent
   qualification and immutable S154 archive. Update CHANGELOG with
   internal implementation scope and explicit unchanged public behavior.
   Do not start a dependent step until the accepted snapshot is verified.

## Draft feedback

Run 49029087656 at 12d649da passed lint, format, types, all seven
architecture tests, active API, composition and test contracts, and
1719 unit tests (eight additional role cases). Exact existing plan,
response and ledger tests passed. Four explicit same-layer command
imports were recorded in the existing plan-file allowlist; no broad
allowance or layering change.

Earlier draft requests: 49028769746 was refused because library_tests
is only available with the backend layer; 49028836425 reported one
formatting difference in the new test; 49028937943 reported the four
new command imports. Corrected the request, formatting and exact
allowlist only. No product assertion was relaxed.

Status: source checks passed; full Ready and permanent evidence pending.

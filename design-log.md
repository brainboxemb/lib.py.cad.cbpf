# Step0100 — explicit instances and immutable definition variants

Status: candidate. Controlled [Change 0204](docs/dhf/changes/0204-explicit-component-instances.md), #489 / #496; consumer follow-ups #493 and #494. Accepted S99 baseline 2b337058, permanent 47551523473 and snapshot/step0099 verified. Current doc-track baseline 894c84ee includes Changes 0201, 0203, 0205 and 0206.

## Decisions and production comparison

Production Forge v0.27.0 1d9881646f95a57124f08dee5126a8f66c441a10, cadlib/src/scpf/assembly.py, supplies the precedent for shared definitions, linked occurrences and copy-time pose. The S99 backend realizes all definitions, copies and captured placements separately. S100 extends the public decorated callable with explicit instance() and immutable factory presentation variants, while preserving ordinary independent constructor calls and copy inheritance. No production API/implementation changes; no claim that production has the new API. No new native instancing primitive is required. Fresh links use an optional neutral IR pose policy; old copy JSON remains identical.

Reuse is confined to the active authoring owner; exact factory identity, canonical bound immutable constructor values and normalized presentation are significant. Distinct symbolic bindings are not merged by numeric equality. No process-global registry; unsupported mutable or variadic instance arguments are rejected, ordinary calls retain their behavior. A selected standalone editable root builds independently of earlier fixed instances. Direct explicit instance roots (including imported variant aliases) use the existing automatic parameter binding after genuine callable identity validation. No hidden seed occurrence. Factory colors accept Red/Blue and #RRGGBB; existing handle color rules unchanged. Different presentation variants are separate definitions, not an asserted native shared BRep across colors.

#493: reuse the existing qualified applied additive pattern predicate for shell history continuity; exact current native face observation remains mandatory, with ambiguity rejected. No blanket permission for other patterns or arbitrary face picks. #494: investigate actual native telemetry with tiny independent probes; no synthetic counts or relaxation of consumer checks.

## Deferred / limits

Explicit joint semantics, sheet metal and broader symbolic copy history remain separate. Mitcad assembly capability is not broadened. No native telemetry reporting change without upstream contract evidence. Actual consumer migration and publishing remain independently owned.

## Qualification

Source 267b0dcf / 47556053530 passed 1362 unit, 69 integration, 272 tooling (9 skipped), 5 architecture and API/docs checks, 80.6 s. Exact focused native and final full primary evidence remain required; do not treat candidate as accepted or modify S99 archive.

Exact focused native checkpoint 2480f25c / 47556282705 GREEN: 1365 unit, 69 integration, 272 tooling (9 skipped), 5 architecture and 170 selected native tests (315 deselected), total 159.1 s. The two new instance cases and shell-port regression all passed, including unique exterior/rim and rejected ambiguous inner-floor lineage. API/docs and independent module checks green. Additional compact path-cut telemetry case pending; no product changes since this green checkpoint. Final full primary/permanent acceptance still required.

Exact follow-up focused checkpoint fa319077 / 47556810001 GREEN: 1365 unit, 69 integration, 272 tooling, 5 architecture and 105 native tests (381 deselected); 104.5 s. #494 reproduced independently in two minimal models. Single height edit and restoration report recomputed/restored 1/0; atomic height+spacing and reverse report 0/0. A single parameter driving detached Path2D pocket geometry and linked occurrence placement reports 0/0 on both edit and restore. Actual table values, independent measured volume/bounds, pocket rays, native identities/transforms and saved reopen passed. Raw direct parameters.change responses preserved in CI log and artifacts. This proves native telemetry discrepancy, not stale geometry and not a Forge lowering failure. Native counter semantics/upstream reporting fix remain open in #494; no synthetic counts or existing consumer gate change. The final candidate adds one source test for named assembly reuse and reconciles Change 0207, with no product code change since the green checkpoint.

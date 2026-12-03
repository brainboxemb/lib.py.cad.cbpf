# Change 0079 — S56 consumer Bracket, Hole and named-edge parity

Status: maintainer approved 2026-12-02, after S55. #234/#236, catalog #331. Production v0.30.1 pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, accepted DEV S54 c68b93183c1587849f79d848193485c9bb9f4e0f. No production or consumer edits. S55 must be accepted before S56 merge. Shift Mitcad to S57 and composition gate to S58.

## Hole family

All four constructors accept numeric depth and keyword through_all. Omitted both or explicit true with no depth means native through-all; numeric depth alone or explicit false with positive depth means blind. Reject explicit false without depth, non-bool flag, and true with numeric depth. Remove public Depth.THROUGH_ALL spelling in this snapshot; retain internal extent representation and IR serialization. Keep symbolic dimensions, d/r alternatives, native feature identities and existing default behavior.

Absolute .at with no direction records unresolved entry on exact receiver. SolidCraft 0.53 solid.hole explicitly documents position on actual face, native inward default, symbolic entry expressions and exact targets. Omit direction and depth where appropriate; do not reconstruct normal from nominal bounds or use a global Z default. Qualify actual inward drilling and fail-closed missing/ambiguous surface behavior; if native ambiguity is not rejected, obtain stronger kernel selection evidence or explicitly bound support. No guessed face. Explicit direction remains supported; native semantics documented. Keep attached sketch path and existing Plate edit evidence.

## Named segment adjacency

Edges.between(a,b) retains two exact segment names, distinct and nonempty. Resolve unique shared authored vertex using contour identity and ordered endpoint connectivity, including closure. No coordinate coincidence between separate contours, wildcard expansion or arbitrary vertex choice. Reuse existing named vertex native provenance binding; reject absent, duplicate, nonadjacent, rounded/removed or ambiguous surviving edges. Native topology and actual edge selection remain backend responsibilities. Preserve user-facing selector intent in inspection where possible, no public API duplication.

## Qualification

All existing tests and fixtures migrate active public extent syntax only; historical snapshots unchanged. Native Bracket uses XZ L-profile, named edge fillet and two separate absolute holes at (25,-15,0), (25,-45,0); independent bounds, volume, bore centers, correct entry and native feature history; save/reopen and independent dimension edits. Add positive/negative/rotated entry normal, invalid/off-face/ambiguous cases, all depth variants, symbolic coordinates and explicit override tests; add adjacency reversal, closure, duplicate names, nonadjacent, actual edge provenance and parameter edits. Preserve Plate exact seven parameters and existing full native edit sequence. Full current-head qualification before merge; no implicit new generalized TOP or attachment capability.


## Native finding and corrective boundary

Focused run 46986937582: 53 static, 890 unit, 51 integration, 294 native and 1 docs test passed, including independent Bracket and its saved-design edits. Two required native rejection tests failed: SolidCraft silently accepts a no-direction hole starting at an edge or corner. Do not weaken these tests. The native `view.pick` 0.53.0 schema exposes exact ray intersections, face identity, and edge/vertex indicators; `expr.evaluate` evaluates authored length expressions in the actual native parameter table. Validate an omitted-direction absolute entry with near-entry rays scoped to the exact receiver, requiring one unambiguous actual planar face. Reject boundary hits and absent/ambiguous native evidence; do not infer trimmed face membership from bounding boxes or primitive history. Keep original symbolic coordinates in the actual hole command; the native kernel still determines direction and through-all depth. Initial execution guard does not guarantee rejection during later independent native edits that move an entry onto an edge; qualify valid edits and document that limitation. Explicit direction stays on existing native path.


## Additional independent consumer blocker #237

Remote tool PR brainboxemb/tool.cad.forge.remote#27 reported an actual embedded host failure in Step0052 Plate: `timeline.inspect` successfully returned a feature object containing `error:null,warning:null`. EmbeddedConnector incorrectly treats the presence of the error key as a transport failure. This defect remains in S54/S55. Correct only the embedded normalization in the new S56 snapshot: null diagnostic values are preserved as valid native metadata, non-null error payloads retain the existing failure handling; do not loosen JSON-RPC envelope validation. Add focused connector tests for both paths and native CLI-backed direct-callback Plate geometry, feature pattern and saved-design edits. The actual WIT/remote host acceptance remains the consumer's independent gate; a native CLI-backed callback does not replace it. No frozen snapshot patch or consumer repo modification.


### Implementation evidence

Initial S56 run 46986937582 qualified the Bracket and its native edits, but exposed two ambiguous absolute hole entry cases accepted by the kernel. Do not waive these checks. Run 46988338902 exposed tangent world-axis ray warnings in SolidCraft 0.53 and two typing errors. Candidate a7bd268bf2775aca6104ac07f5ecf8cfae6e59df instead aims native rays along actual observed planar normals at the entry; trimmed membership and identity must still come from exact native ray hits. Native warnings remain fail-closed. Includes #237 nullable embedded diagnostics fix and native CLI-backed callback regression; independent WIT/remote host qualification remains required. S56 reconciled with accepted S55 dev 8bd1691b8c994d742f0101cf21c621a14b27ef36. Full current-head qualification pending.


Accepted 2026-12-03: exact current-head full qualification 47053498554 passed all gates, 1301 tests including 299 native. Squash-merged #238 to dev a19f64cadac20eaa687d1d0094aa9c4fb2308638. No tolerance or required test reduction. Native CLI-backed embedded callback is qualified; WIT/remote host remains external.

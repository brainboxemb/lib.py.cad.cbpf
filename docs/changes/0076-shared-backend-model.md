# Change 0076 — S54 shared backend runtime model and first adapter boundary

Status: maintainer approved architecture direction and continuation 2026-12-02; bounded implementation of the existing contract. Depends on accepted S53 (OO ownership change 0077); no public modeling API, connector protocol, or ExecutionResult changes. #210 and audit #230. See [design](../design/shared-backend-adapters-connectors.md).

## Evidence and scope

Production pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 (v0.30.1). Production SolidCraft and Mitcad use different native operation and feature identities: SolidCraft returns live body names, face indices and timeline identities; Mitcad dispatch/operations emits add_feature commands with symbolic native refs (e.g. sk.uid) and maps semantic Boolean paths to command indices. Mitcad production dispatch currently does not implement HoleIR; attached/native topology parity is not established. Do not copy SolidCraft identifiers or command shape into common code, or treat a compiled Mitcad document as native qualification.

S52 SolidCraftBackend._execute_solids currently owns ordered result lists, live bodies, named feature references, result cardinality and final root reconciliation; these policies are generic. It uses actual face queries for both Hole and attached Sketch. Move these small, proven seams to a shared execution model and selection module under forge.backend; retain native response decoding and native operation execution in the existing SolidCraft adapter. No new public Model object, no speculative universal command layer, no additional geometry kernel.

## Internal contract

- A per-owner execution model records ordered results with opaque hashable body/feature handles, live membership, named feature results and final roots. It rejects missing/stale/multiple operands, duplicate live identities, missing feature sources and inconsistent surviving root sets. The adapter determines actual consumed/created identities from validated native responses and retains native operation-specific validation. Mirror/copy retain source; Boolean/rename and other existing operations retain their qualified semantics.
- A shared planar-face observation contains an opaque adapter-local face handle and normalized outward normal. Shared policy matches exactly one observed planar face to the existing semantic selector; missing/ambiguous results fail closed. Local-frame intent resolution preserves S52's bounded behavior, not arbitrary topology inference. Adapter validates native records, decodes the chosen actual point and exact-history flag and binds it natively. No native protocol fields or integer/string assumptions in shared selection.
- Shared code has no concrete adapter, transport or frontend imports. Existing SolidCraftBackend composes the shared model; its current native modules are the first concrete adapter. No directory migration solely for naming. Process, scripted and embedded connectors keep their proven contracts unchanged.

## Acceptance and impact

REQ-001/002/008/012/014/015/027. Unit tests use both string and non-string opaque handles and independent normalized face evidence; check lifecycle, consumed vs retained sources, distinct owner scopes, named identity and ambiguity/missing/invalid cases. Existing SolidCraft tests including exact Plate, attached Sketch, copy, split/empty Boolean and component ownership retain their original assertions; native and embedded contracts remain unchanged. Full active-step gate before dev merge; no second-adapter or expanded geometry claim. S54–S57 review concrete native operations, generic reference/placement semantics, Mitcad feasibility and composition gates separately. No production modification.

# S56 second-adapter feasibility — Mitcad

Status: technical investigation; no adapter implementation or native qualification claimed. #210 / REQ-015. Requires accepted S54 execution boundary and review of S55's reference contract.

## Version and evidence

The captured headless MCP reference in brainboxemb/tool.cad.reference/reference/mitcad/versions/0.79.0 is a usable starting point. SOURCE.json blob cba0041c5e9396f624de9ef944ac1d5c3e44bcaa identifies mitcad-cli 0.79.0, MCP protocol 2025-11-25 and runtime image ghcr.io/brainboxemb/cad-mitcad@sha256:c649ad2770ef25608a1bc5bf8fea2cfd29fa472ea16a34617eee4a57318c4d70. This is the captured runtime candidate, not a decision to change the current SolidCraft pin.

Production Forge v0.30.1 (538faa7) Mitcad dispatch emits typed add_feature definitions; it does not yet lower HoleIR. The actual newer reference documents a native hole operation. Do not copy production dispatch limitations into the neutral public contract.

| Reference | Captured blob | Relevant evidence |
| --- | --- | --- |
| features/box.json | 42b3b209bb99acb004b4c997e0d085da1f48a306 | Plane-local corner, dimensions, signed height, symbolic corner expressions; native named faces. |
| features/fillet.json | 48c4bb9a1f2c8dc5ea4f7aacbccaf6538e97145c | Body uid and native edge names, constant radius. |
| features/hole.json | ea1caee2484142ac69440ea9811ba8ee10cd4096 | Actual face/body references, face_offsets, sketch_points and native through_all extent. Face points are projected onto the face plane. Thread standard and explicit diameter semantics differ: ordinary threaded holes ignore diameter. |
| queries/faces.json | 8983d380a240db69c812b70b7d9449db97febe7e | Actual topological names, optional geometry, surface type, normals and paginated filters. |
| queries/bodies.json | 3b25aeea751a0035c16d450b95eb18ac94a4f51c | Native uid, owner, kind, volume, bbox, shape version. |
| commands/add_feature.json | 876445d68b206bf23830d419b67c810caaebe3ca | Native feature UID, recomputation, own component and typed definitions. |

## Adapter and connector boundary

Mitcad uses a document handle and MCP tools: document_create/open/save/close, model_command, model_query, model_render. Do not emulate SolidCraft's execute command, body-name binding or face index. Model_command returns observed changes and can fail with a feature remaining in history; inspect isError/failed_features and preserve failure evidence rather than treating a reply as proof of success. Take identity from the response or a real query, never predict F-number identifiers. Normalized observations use an actual native face name (alias resolution to be qualified), normal and opaque identity. Shared selection decides unique match; adapter owns all native schema and coordinate binding. Query pagination must not hide an ambiguous face. Shared body execution owns result ordering/live set; adapter translates observed created/changed/removed native UIDs. Keep protocol/session and transport separate; no forced JSON-RPC SolidCraft compatibility.

## Smallest real native milestone

1. Confirm runtime launch, initialize/handshake and workspace, create and close document; scripted connector tests verify exact protocol envelope only.
2. Execute a single authored Box in both backends with the same origin/anchor and dimensions; independent bbox, volume and solid kind assertions. Save/reopen and vary a dimension without Forge replay.
3. Execute Box -> vertical fillet -> query faces -> through-all Hole on TOP, using actual returned names and native extent. A simple centered hole is first; do not prematurely port the entire pattern/slot/feature catalog. Verify exact receiver, one solid, independent volume/bbox, actual hole wall geometry, native feature history; vary height and diameter after save/reopen. If an offset cannot be associative with direct face placement, test native sketch point or face_offsets before widening scope.
4. Repeat on SolidCraft with the same authored contract and comparable geometric tolerances; demonstrate shared policy consumed real observations from two distinct adapters. Fail closed if name aliases, multiple planar candidates, missing support or owner ambiguity cannot be resolved.
5. Keep existing SolidCraft qualification independent of the additional runtime. Report supported, limited and unverified operations by adapter and version. Do not imply full parity, ordinary threaded drill overrides, arbitrary placements or common public result handle types until qualified.

No external repository modification, runtime invocation or second-adapter qualification performed in this investigation. The runtime and native commands are documented, not executed.

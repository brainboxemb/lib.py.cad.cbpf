# Change 0280 — Native feature response identity (S118, #618)

Maintainer-approved continuation of #597 after accepted S117 source
`230e01352ee5bb603ff06154f0e02edd60b2a18f`, permanent run 47827977257 and snapshot ff4778db.
Production SCPF parity pin remains 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
No public API, IR, geometry or ownership contract change.

## Design impact and checkpoints

1. Integrate exact #616 test-track payload; synchronize step.txt, build.yml,
   ci.yml and design log for S118. Preserve the accepted snapshot.
2. SolidCraft 0.57.0 structured solid.cylinder and solid.cone output
   schemas (FeatureResult) require feature and name. For root-level
   unnamed applied cut pattern sources, consume these observed fields
   directly rather than inspecting the just-created feature by ID.
   Preserve explicit named/configuration, suppressed and component-owner
   observation paths. Reject malformed identity/name; do not infer names
   or hide malformed responses with fallback calls.
3. Preserve existing native transition validation, saved-edit geometric
   oracles and exact pattern source identities. Add cheap negative response
   tests and assert the composed-cut native trace has no redundant
   timeline.inspect calls for the eight cylinder/cone sources.
4. Investigate broader response schemas and native face fillets against
   exact owner/selector/replay semantics. Do not remove unrelated guards
   or claim equivalence before evidence.
5. Run cheap gates, then current-head/base primary qualification and
   governed merge, permanent evidence and immutable archive.
   Measure actual wire calls and code changes; report any deferred slices.

Native reference: tool.cad.reference/dev, reference/solidcraft/versions/0.57.0/describe/solid.cylinder.json and solid.cone.json.
The published output schema defines name as the new feature's name.
The S117 audit and independent trace corpus (#597) provide candidate
evidence, not acceptance. Configuration's name-to-ID verification remains.

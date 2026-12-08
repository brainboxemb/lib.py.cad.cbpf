# Change 0328 — Feature-owned component placements

## Objective

Determine whether SolidCraft 0.57.0 can independently suppress two placements
of one shared plate definition in a saved assembly configuration. S130 is
the follow-up to S129 (#693), authorized in #700 on 2026-12-08. S131 (#702)
owns the specification audit and is not part of this change.

## Acceptance and non-scope

The independent model is the S129 screen (80 x 10 x 50 mm) and one plate
definition (80 x 2 x 50 mm). Screen bounds are (-40,-5,-25) to (40,5,25);
plate placement centers are (0,8,0) and (0,-8,0). The plate bounds are
(-40,y-1,-25) to (40,y+1,25). Screen and plate volumes are 40000 and 8000
mm3 respectively. Desired rows Front, Rear, Both and None contain 2, 2, 3,
and 1 closed physical bodies (volumes 48000, 48000, 56000, 40000 mm3).
The two placement identities must survive suppression/restoration and reopen,
with matching native table, physical mass, BOM and STEP export. One definition
must remain shared. Bounds and volume tolerance: 0.001 mm and 0.001 mm3.

Do not implement display-only hiding, parked/reference seed, duplicate
definitions, zero-sized geometry, Python rebuild or a new configuration API.
The native engine is pinned; a new public contract or engine change requires
separate approval. A bounded negative feasibility result is not delivery of
the desired four-row capability.

## Ordered work

1. Inspect pinned production SCPF, CBPF and native source for actual
   placement-producing features, configuration targets and binding ownership.
2. Run a direct native characterization of one plate seed and its
   pattern-owned rear copy, including saved table rows Front and Both,
   stable copy identity on restoration, physical bounds/volume, BOM and mass.
   This tests the known supported subset, not the four-row contract. Do not
   map occurrence IDs to feature IDs.
3. Investigate whether a second feature can own the seed's placement without
   suppressing the shared geometry or leaving an extra physical seed.
   Record the exact missing primitive and remaining untested export/row
   behavior if no route exists. Only implement CBPF if a native route proves
   the complete acceptance contract.
4. Review the actual result and decide the bounded S130 acceptance. Coordinate
   with I006 (#699) before changing active_step, and use current-head
   qualification, governed merge, permanent evidence and immutable archive.
   Record the final review after acceptance.

## Source inspection checkpoint (2026-12-08)

- SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
  `cadlib/src/scpf/backends/solidcraft/assembly.py` lines 945–1068 creates
  the first occurrence with component.create, subsequent placements with
  occurrence.copy, then moves them. Its configuration compiler binds
  ComponentFeatureRefIR to definition features (lines 378–433).
  The configuration-installed-feature probe suppresses a cut, not placement.
- CBPF DEV 7ea9ff2a555793b502128da6457ab47a166961f9:
  `src/cbpf/backend/solidcraft/executors/assembly.py` lines 300–376 binds
  copy/pose identity; `configuration.py` lines 29–73 resolves each
  nonparameter column to an observed timeline feature ID/name, not an occurrence.
- SolidCraft 0.57.0 source 7e2995b7b28dc8bde00ff9159c191839a95634f6:
  `crates/engine/src/cmd/component.rs` lines 590–669 and 1169–1218
  create persistent placements; a captured move produces CapturePosition
  (lines 1833, 1991), not occurrence creation.
  `crates/doc/src/assembly.rs` lines 845–906 filters only the occurrence
  IDs owned by inactive Pattern features, leaving the seed. Lines 868–899
  identify the seed from the first placement of the component. The
  upstream test `inactive_component_patterns_keep_their_occurrences_and_joints`
  (patterns_tests.rs lines 1195–1270) explicitly measures the change
  3 -> 2 bodies and restored copy identity; this is source evidence,
  not a locally executed test.
- `crates/doc/src/config.rs` lines 27–43, 441–509 and native schema
  `crates/engine/src/schema/config.rs` lines 86–159 allow feature,
  joint and folder suppression, not occurrence suppression. Folders
  act on their member features/joints. A joint is not a placement.
- Extrude New Component (`crates/doc/src/component_start.rs`,
  `crates/engine/src/cmd/extrude_component.rs` lines 38–69) associates
  the new geometry feature with a newly created definition. It does not
  add a second suppressible placement of an existing definition.
  Suppressing shared definition geometry cannot independently remove one
  placement while preserving the other.

The native source supports physical removal of pattern copies. It does not
yet establish an independently suppressible seed. The missing candidate
primitive is a history feature which creates a placement of an existing
component definition without an always-active seed, or equivalent native
per-occurrence activation. The native characterization remains pending.
No CBPF API change, new public contract or native pass is claimed.

## Iteration 1 — native characterization

Focused qualification [48141282916](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48141282916)
passed on candidate 75d6dd58334fa720f4642b9bf0b89d50d3e5da1c:
1656 unit tests, 160 integration tests, 91 selected native tests, all five
qualification layers. The native test selection ran in 37.48 seconds.
Evidence artifact 16206025387 retains the native files and observations.
TEST-CONFIG-SC-PATTERN-PLACEMENT passed, including repeated activation after
reopening the saved Front row.

| Row | Bodies | Volume (mm3) | Steel mass (g) | Plate BOM quantity |
| --- | ---: | ---: | ---: | ---: |
| Front | 2 | 48000 | 376.8 | 1 |
| Both | 3 | 56000 | 439.6 | 2 |

The restored rear placement has the original occurrence identity. The
screen and front seed are present in both rows. These are physical
observations, not display visibility checks.

Additional source inspection:
- `crates/doc/src/eval.rs` lines 20995–21165 reconciles direct component
  patterns against an existing seed and records only newly made occurrences
  as feature-owned copies. Chained patterns still depend on earlier seeds.
- `crates/engine/src/cmd/features.rs` lines 268–335 and 4534–4654 restrict
  pattern exclusions to copies; the original is retained. Mirror and body
  patterns do not create shared component placements.
- `crates/doc/src/document.rs` lines 7640–7658 creates a first occurrence
  with every public component creation. Internal unplaced components do not
  provide a public placement feature. `component_removal.rs` lines 236–270
  removes identity and joints rather than suppressing them.
- `component.insert_design` with reuse links the same file and selected
  configuration to an existing definition, then adds a direct occurrence
  (native `component_link.rs` lines 3301–3460). Different selected source
  configurations do not supply independent activation of a shared placement.
- CBPF `src/cbpf/ir/configuration.py` accepts parameters and named shape
  features, not occurrence identities. Extending this without a native
  placement primitive would introduce an unsupported contract.

No valid native seed-suppression route was identified in the pinned
source. Rear-only and None remain unproved. A second candidate extends
the native test to STEP export and fresh reimport of the two supported
rows; its qualification is not included in the first result.
The I006 integration is independent and pending. No public API change,
active-step promotion, merge, permanent qualification or archive is claimed.

## Iteration 2 — definition identity and STEP

Focused qualification [48142540413](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48142540413) passed on candidate 0b6ff23435d4cf625cbe4c7551eb27f2618cbe7e. All 1656 unit, 160 integration, 91 selected native tests and eight independent module jobs passed; native selection ran in 38.92 seconds. Evidence artifact 16208590847 retains both STEP files and reopened model observations. The same native definition ID contains exactly one definition body and the expected active occurrence IDs in both rows. Fresh flattened STEP imports reproduce exact active closed-body bounds and volumes. This verifies physical export using the same engine, not a separate STEP reader.

The investigation is complete within its allocated scope. No valid native route for independent seed suppression was identified in SolidCraft 0.57.0. The missing capability is tracked by #705 without a scheduled step; Rear and None are not claimed. No public CBPF change is justified. Qualify the investigation evidence as S130, not a delivered four-row capability. I006 merged at 6d34f389 and permanent run 48142446633 passed. The S130 candidate refreshes against current DEV, keeps its ordered acceptance plan and advances only the accepted investigation step. The S131 planning split from #703 is included in this candidate; no S131 implementation.

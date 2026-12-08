# Consumer blocker register — S125 stabilization

Last reviewed: 2026-12-08. Owner: DEV modeling track ([#654](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/654), umbrella [#423](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/423)).

This is a live engineering register, not a numbered milestone, a replacement
for issue evidence, or permission to merge a consumer diagnostic. Distinguish
accepted library contract, independently qualified consumer, permanent catalog
activation, and broader parity. An open issue does not establish a current failure.

## Baselines

- CBPF DEV accepted S124: `be7e40e2573c721c8b01c52f374de479cc5ca1d0`,
  immutable `snapshot/step0124` at `31622656edde7c02637c65ca9988c81b047f0419`,
  [permanent qualification 48008933132](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48008933132).
- Catalog reviewed DEV source: [6995b3f2](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/6995b3f21aff3187e61bb61c6865818397c0751c); MAIN `b5ca145520428702b8f22c3f6d92d16237382d4d`.
  Its exact ci.yml pin is **S121**, `84e953381052c73319491a52aea43ddcc3c7234a`,
  SolidCraft 0.57.0. Stable catalog [47903143263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47903143263)
  passed 64 native cases / 49 published variants. Current catalog DEV plan
  records 52 active cases and the same 49 published variants.
- [Catalog plan](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6995b3f21aff3187e61bb61c6865818397c0751c/docs/plan.md)
  and [migration history](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6995b3f21aff3187e61bb61c6865818397c0751c/docs/migration-history.md).
- Preserve the [S95 register](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0309054d7b38b6d3f1d3857d19b9366d9ce94ad2/docs/notes/planning/consumer-blockers.md)
  as historical evidence. Its priorities and original repo names are not current
  implementation instructions.

## A. Accepted library / outstanding consumer work

| Scope | Evidence | Next acceptance |
| --- | --- | --- |
| [#620](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/620) fixed sheet driver expressions | S121; actual three-rail Simple MFT passed catalog #115, [47880199845](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47880199845), then stable S121 full gate. Linked 1000/1000 mm plus independent 519 mm, 40/40/21 openings, saved edits and 11 closed bodies. | No repeat upstream implementation. Independent editable multiple-switch scope is not implied. |
| [#412](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/412) Assembly / Hinge | S120 native revolute, actual consumer #116 on S121 [47881575015](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47881575015), subsequently activated in stable catalog. | Keep other joint kinds / chains / symbolic frames distinct; no Hinge migration blocker. |
| [#595](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/595) semantic sheet edges | [S122 review](../../dhf/history/reviews/step0122-semantic-sheet-edge-selection.md), actual bracket witness with saved edits, exact names and original STEP. | Catalog [#5](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/5) integrates accepted S122; original straight surviving closed-base edges only, not arbitrary formed edges. |
| [#604](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/604) exploded presentation | [S123 review](../../dhf/history/reviews/step0123-native-exploded-views.md), saved views, native display, physical occurrence properties, BOM and whole STEP. | Actual MFT integration and direct interference comparison in assembled state remain outstanding; no geometry variants as workaround. |
| [#522](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/522) drawing | [S108 review](../../dhf/history/reviews/step0108-native-drawing.md), native drawing intent and actual export. | SamplePlate and Wall Hook catalog drawing generation/publication remain separate. Existing reference drawings are not new native output. |
| [#440](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/440) detached multi-profile cut | S95 and actual detached four-bay consumer [47510781584](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47510781584), one native cut, independent STEP and saved edits. | Do not repeat this bounded implementation; attached composite datums remain a distinct #349 scope. |
| [#435](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/435), [#436](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/436), [#450](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/450) | S96 local-name and taper consumer retests; S97 isolates later ownership failure to occurrence.copy (#487); S98/S99/S100 catalog progression and accepted frame #467 are recorded in migration history. | Historical specific failures are not established current blockers. Check exact remaining contract and reproduce on accepted S124 before opening a repair. No broad closure of umbrella issues. |

## B. Open evidence / intentionally deferred scope

| Scope | Classification and next action |
| --- | --- |
| [#591](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/591) loft construction outlines | Older catalog render complaint; 23 closed physical bodies. Accepted S124 native traces confirm visible Loft new/join section sketches even after reopen; SolidCraft 0.57.0 omits Loft from default consumed-sketch classification ([native source](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/engine/src/view.rs#L1812-L1880)). See [investigation](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/591#issuecomment-7511164233). Direct native diagnostic #666 / run 48027535177 confirmed standalone and linked Loft cut sketches remain visible after reopen while the Extrude control hides them; explicit hide persists and geometry is unchanged ([evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/591#issuecomment-7512183030)). Upstream visibility correction, runtime adoption and actual catalog requalification remain outstanding; no CBPF geometry workaround. |
| [#210](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/210) associative relative placement | Explicitly deferred low priority, non-blocking. Catalog [#51](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/51) Plastic Enclosure in-plane feature association is an additional capability; original production emitted literal positions. Verify actual consumer separately. |
| [#349](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/349), [#302](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/302), [#297](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/297) | Broader composite cardinal datums, recessed face seats and arbitrary rotated-plane mirror respectively. Retain qualified narrower geometry; no evidence here of a fresh S124 failure. |
| [#403](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/403) | Parked native tangent/path representation defect reproduced outside Forge on 0.54.1. Not a general mirror failure. Reproduce on 0.57.0 before claiming a current regression or fix. |
| [#574](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/574) overlap cuts | Historical diagnostic #579 distinguishes rounded/patterned analytic probe from original square-ended artwork. Do not equate them; reconcile actual reference evidence before resuming. |
| [#413](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/413), [#423](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/423) | Umbrellas: accepted bounded sheet and drawing/presentation contracts are not blanket manufacturing/export parity. No new public Unfold/Refold family authorized by these issues. |
| [#645](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/645) | Separate embedded-memory export candidate, scripted source gate green at 64c7fd11; not actual CAD export proof or an accepted pin. Preserve ownership and reconcile only with concrete guest requirements and current qualification. |

## C. Catalog-owned integration and design

- [#133](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/133):
  idiomatic public CBPF authoring audit; keep independent verifier/replay assets
  out of active model source. Do not introduce model-specific library workarounds.
- [#119](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/119):
  project descriptors and cross-owner imports, distinct from native modeling.
- [#11](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/11)
  and [#12](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/12):
  invalid tangent-domain design inputs require explicit geometry/fit approval.
  Installed/elastic preload and Small/Large tube configurations remain parked.
  They are not blanket proof of a missing library API.

## D. S125 stabilization decision

See the [S124 release compatibility review](../research/production-parity-inventory-s124.md) for the exact stable-to-development API delta, pinned production comparison and remaining reader gaps.

S125 is the explicitly authorized stabilization and API reader milestone,
not a new modeling capability. Preserve all 165 operation IDs and current
public behavior. No newly established CBPF geometry defect requires a
library workaround; qualify any concrete future defect using independent
geometry and saved/edit/reopen evidence. Keep catalog, runtime/Remote and
CI work in their own lanes. The S124 archive remains immutable. S125 full
qualification and release review must complete before MAIN promotion.

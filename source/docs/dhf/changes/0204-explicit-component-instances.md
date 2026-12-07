# Change 0204 — Explicit component instances and immutable definition variants (#489)

Status: proposed S100 design, maintainer-requested 2026-12-05. S99 #491 squash 2b3370586b79c9652eacb8a42074c186b431c8ee; permanent qualification 47551523473 and archive succeeded. snapshot/step0099 read back. This document may be prepared while CI runs; S99 archive is verified; implementation authorized by maintainer continuation. Reconcile concurrent documentation changes before final qualification.

## Public contract

```python
@component
class Coupler:
    width_mm = 10

    def build(self):
        return Box(self.width_mm, 6, 4)

RedCoupler = Coupler.with_material(Material("PETG", density_g_cm3=1.27)).with_appearance("Red")
BlueCoupler = Coupler.with_appearance("#0000FF")

left = RedCoupler.instance(name="Left").at(x=-40)
right = RedCoupler.instance(name="Right").at(x=40)
other = BlueCoupler.instance().at(y=50)
linked = left.copy().move(y=20)
```

The example is intentionally a small independent box concept, not a catalog model. Explicit instance() shares one compatible authored definition within the current owner. Every new instance starts at parent-local identity, regardless of earlier placement, rotation or editable translation. copy() still inherits the source's logical pose at copy time. Subsequent independent placement is unchanged. The first instance creates exactly one physical occurrence, never an unused seed. Calling the decorated factory normally continues to create an independent definition/first occurrence, as today. Separate parameter values and definition presentation variants use separate definitions. Nested owner scopes and independent model loads do not accidentally alias.

with_material() and with_appearance() on the decorated factory return new immutable, callable definition variants; neither constructs geometry nor mutates the original factory. Constructor parameters named material/appearance remain passed through unchanged. Existing completed Component handle methods retain their same-handle/pre-exposure semantics. Body-specific presentation overrides defaults; assembly child defaults remain independent. Variant-level color input accepts existing #RRGGBB and a documented finite named RGB palette (at least Red/Blue as requested); normalize before IR construction. Do not silently relax the legacy opaque-hex contract on other receivers or claim all CSS strings are supported. Confirm the final palette in API/tests. Material values use the existing Material contract.

## Production comparison and scope

Production Forge v0.27.0 1d9881646 and build123d comparison establish the linked-copy/copy-time-pose precedent, not a native fresh-instance API proof. Preserve DEV S99 public calls, placements, old serialization and root parameter binding. This is an additive API extension. Native sharing between *different* material/appearance variants is not promised; realize separate definitions with the existing presentation mechanisms. No change to production Forge or runtime. No joint implementation, no global definition cache, no arbitrary symbolic-copy expansion. Mitcad capability must remain explicit rather than silently mis-realize identity semantics.

## Implementation plan and acceptance checkpoints

1. **Neutral semantics first.** Optional identity-vs-inherit policy on OccurrenceIR; default legacy copy and unchanged JSON for existing models. Fresh source references its completed first definition. Apply policy in both logical pose folds (backend/core/assembly.py, ir/assembly_placement.py), and only inherit placed/symbolic restrictions for actual copies in SolidCraft preflight. Existing three-phase native realization remains; native copy from identity seeds creates a fresh occurrence before placement. Prove copy-of-copy, fresh-after-rotated-source, fresh after editable source, datum paths and unchanged legacy JSON in cheap tests. Do not fabricate a reset move.
2. **Factory and scope.** Preserve genuine marked FunctionType decorated callable and signature/wrapped metadata; expose typed factory interface without requiring users to import it. Attach explicit instance/variant operations to the factory closure. Owner-local registry in AuthoringScope, keyed by original factory identity, normalized material/appearance, canonical bound arguments (constructor defaults or inherited fields, using the same binding logic as instantiation). Exclude occurrence name; exact literal types and symbolic expression/binding identity are significant. Do not call arbitrary equality/hash for user objects; reject unsupported mutable/unkeyable instance parameters explicitly or document non-reuse before qualification. Without an active model owner, build independently; no global cache. Cache only a completed sealed first definition. Failed builds leave no cached entry or registered incomplete roots. Later occurrence creation uses exact source reference and existing owner validation. Variant creation itself has no model roots. First explicit instance and linked occurrence retain the existing shared placement API, no synthetic first occurrence.
3. **Root binding and compatibility.** The current loader marks genuine factory functions (frontend/components/parameters.py), and parser rewrites explicit local/imported model root calls. Preserve ordinary factory and function-root selection, imported root behavior and editable constructor/default fields. Mark instance callable explicitly; extend runtime-checked root binding for direct model=Factory.instance(...), model=Variant.instance(...) and direct variant chains. Evaluate the user expression once; only recognize genuine marked callables, not arbitrary objects with an instance method. Keep existing ambiguity/rebinding checks. Test local and imported aliases, ordinary constructors, nested child defaults, exact parameter identity, and failure atomicity. No opportunistic broader Python preprocessing.
4. **Presentation and compact tests.** Source tests for immutable chaining, canonical parameter keys, owner-local reuse, independent colors/materials, ordinary calls unchanged, shared definition identity and distinct labels. Small native fixture: mirrored offset box with a height parameter, two fresh instances after a rotated/moved first, a linked copy inheriting pose, and independent presentation variant. Inspect actual native component/occurrence memberships, transforms, volume/bounds, material density and RGB, save/reopen and independent dimension edits. Add a separate small symbolic placement fixture only if the combined case cannot prove it clearly. No consumer assembly in Forge CI.
5. **Qualification.** Cheap lint/format/types/unit/integration/API first, then focused assembly/presentation/parameter native collection; full exact-head primary and permanent qualification. Update canonical API, SPEC/BKS/VER/TEST traceability and step report. No claim that S99 copy tests already qualify the new instance() API. Keep S99 frozen.

## Design risk

The decorated class is currently replaced by a function, and root discovery uses identity rather than arbitrary attributes copied by wrappers. A callable-class redesign would disturb that contract; preserve the real factory function and test detection. Existing ComponentIR includes its first occurrence, so avoid a second physical occurrence merely to normalize handle type. The registry must be owner-scoped, not globally shared across sibling assemblies or script executions. Existing native material and naming rules apply. Owner identity and measured geometry, not only native response IDs, are acceptance criteria.


## Reconciliation

Adopt dev d5828fac (Changes 0201 and 0203, Hugo/native specification navigation). Rename this proposal from 0203 to 0204 to avoid duplicate change IDs. Preserve all upstream Pages/module files without modifications. No archived S99 changes.

## Checkpoint A — neutral pose policy

Implement optional inherit_pose=False on exact definition links; old copy JSON remains identical. Update numeric and symbolic datum folds and SolidCraft preflight. Existing three-phase native copy realizes identity without a synthetic reset. Tests distinguish copy-time rotation and fresh identity, including independent editable translations. Source qualification required.

## Checkpoint B — explicit factory operations

Retain marked callable factories and add typed protocol and definition-variant closures. Scope-owned registry uses normalized constructor/field arguments, typed immutable keys and strong symbolic identity references; rejects unsupported mutable/custom instance arguments and variadic constructors without altering legacy calls. Seal first successful instance; restore registry on failed authoring. Fresh links start at identity. Initial variant palette Red/Blue plus opaque hex, legacy handle colors unchanged. Root selection changes and full tests are next; no acceptance claim yet.

Checkpoint A run 47554110578 green: 1354 unit, 69 integration, 272 tooling, 5 architecture; 70.8 s. Reconcile dev 147324b6 / Change 0205 without Pages edits. Add runtime-checked explicit instance root selection; selected editable roots are built separately rather than accidentally sharing a fixed definition. Unit tests cover local factory/variant roots, argument identity, rollback, immutable variants and legacy calls. Maintainer-approved consumer follow-ups #493 bounded shell-lineage regression and #494 minimal telemetry probe remain separately verified within this step; no speculative upstream fix.

## Checkpoint C — bounded consumer shell lineage (#493)

Reuse the existing S98 immediate applied additive pattern eligibility predicate in both lowering and shell history selection. Do not treat other patterns as supported. Current native face selection still demands exact unique surviving lineage, and rejects ambiguity. Add compact rounded tray / annular post / later exact OUTER_FRONT port cut with expected independent volume, saved wall/post/pitch edits and reopening. Existing source and native ambiguity controls remain unchanged; add dedicated post-pattern split control if needed. No consumer geometry or pins changed. First factory source gate stopped only at test formatting; apply exact formatter correction before native checks. #494 telemetry probe pending.

Cheap gate 47555337900 passed lint/format but stopped at the exact decorator return contract: documentation validator expects Callable[..., Component/Assembly]. Explicitly opt the two current decorators into the typed ComponentFactory protocol annotation; preserve strict historical Callable validation for old snapshots. Add canonical API description and independent expected IR example for fresh red instances. No Pages renderer or navigation changes.

## Checkpoint D — compact native test design and #494 telemetry

Add two small native cases. Mirrored offset box with two fresh instances (second after rotated/placed first), copy-time inherited rotation and independent blue variant. Inspect exact definition/body membership, four independent measured bounds/volumes, density/RGB and reopen/height edits. Separate editable case instantiates after a symbolic first pose; edits shared box height and independent spacing singly and atomically, reverse/restore with saved reopen. Native counters recorded unmodified as evidence, not used as substitute for geometry/parameter/ownership checks and no existing gate relaxed. Register these with primary and focused assembly/presentation collections. Reconcile disjoint docs track Change 0206 / dev 894c84ee78a4425348289e742e581e71a756ecb8, no product overlap. Source gate remains required before native execution.

Source gate 47555586314 passed API preflight, lint/format, all 240-source-file mypy checks, 5 architecture, 272 tooling and 1362 unit tests. Test review inventory rejected importing the model compiler in a frontend-owned test. Move only explicit-root tests to unit.engine and retain direct factory tests in unit.frontend; add the missing Given/When/Then contract. No review gate weakening. Run source-only on the combined candidate before selected native qualification.

Strengthen shell regression with exact exterior/front/right/bottom/rim observations, explicit split-floor ambiguity rejection and native port-plane inspection after saved edits. Add canonical SPEC/BKS/VER/TEST traceability for both instance semantics and the bounded shell fix. #494 probe now asserts actual parameter table values as well as native transforms and measured geometry. Correct the reported Ruff differences on the new native fixture before source qualification.

Add independent source tests for imported variant root binding exactly once, explicit editable root after an earlier fixed instance, and semantic datum alignment of a fresh instance after the first was rotated. These are additional contract tests, not native consumer fixtures.

Exact source checkpoint 267b0dcf / 47556053530 green (1362 unit, 69 integration, 272 tooling with 9 skipped, 5 architecture; 80.6 s). API preflight/contract and documentation generation passed. Proceed to focused native qualification with three additional source tests, still fail-fast on cheap gates. No accepted step marker or consumer pin change.

#494 further evidence: catalog single-edit run 47551950642 on 29eb7506 confirms zero/zero for rear_side_rail_mm alone and restoration, not only atomic batches; all independent geometry/placement/table/reopen checks pass. Depth and bore edits have nonzero counters. Source inspection shows rear_side_rail_mm drives Path2D bay vertices and linked arrow x positions. Add minimal single-scalar detached rectangular path pocket + linked detail placements, independent volume/ray and transforms, saved reopen; record native responses without asserting unproven telemetry semantics. Retain the atomic box/spacing probe and existing consumer gate.

Exact focused native checkpoint 2480f25c / 47556282705 GREEN: 1365 unit, 69 integration, 272 tooling (9 skipped), 5 architecture and 170 selected native tests (315 deselected), total 159.1 s. The two new instance cases and shell-port regression all passed, including unique exterior/rim and rejected ambiguous inner-floor lineage. API/docs and independent module checks green. Additional compact path-cut telemetry case pending; no product changes since this green checkpoint. Final full primary/permanent acceptance still required.

## Final candidate preparation

Reconcile disjoint upstream Change 0207 (family rendering compatibility gate) at 0532acc26523cb35f6efc29f9f0e4c3aec78d1cb; preserve all Pages files unchanged. Add source proof of named assembly factory reuse and nested child identities. Set active milestone step0100 and complete primary qualification (no collection restriction). Final exact-head/current-base gate, governed squash, permanent qualification and archive required. No historical snapshot or consumer pin change.

Exact follow-up focused checkpoint fa319077 / 47556810001 GREEN: 1365 unit, 69 integration, 272 tooling, 5 architecture and 105 native tests (381 deselected); 104.5 s. #494 reproduced independently in two minimal models. Single height edit and restoration report recomputed/restored 1/0; atomic height+spacing and reverse report 0/0. A single parameter driving detached Path2D pocket geometry and linked occurrence placement reports 0/0 on both edit and restore. Actual table values, independent measured volume/bounds, pocket rays, native identities/transforms and saved reopen passed. Raw direct parameters.change responses preserved in CI log and artifacts. This proves native telemetry discrepancy, not stale geometry and not a Forge lowering failure. Native counter semantics/upstream reporting fix remain open in #494; no synthetic counts or existing consumer gate change. The final candidate adds one source test for named assembly reuse and reconciles Change 0207, with no product code change since the green checkpoint.

# Change 0330 — S130 direct component configuration

Maintainer direction 2026-12-08: restart S130 using the configuration manager's ordinary feature suppression. The rejected pattern experiment in #704 is not a solution and must be removed. Separate native definitions are allowed. Do not require independently suppressible occurrences of one shared definition; do not introduce patterns or a new API before native proof.

## Plan

1. Remove the rejected pattern-specific test, verification and change from the live root. Preserve I006/I007 and immutable historical snapshots. The previous rollback #710 is superseded by this corrected candidate, not an accepted rollback. Keep the existing active-step marker during rework to avoid attempting to replace the frozen S130 archive.
2. Create Screen, FrontPlate and RearPlate as independent native components; create each plate with a named Box feature. Configure both creation features directly, as the UI offers. Test all four saved rows, physical closed-body bounds/volume, default BOM, mass and save/reopen. Record the component records separately: no claim that empty occurrence records disappear. No patterns.
3. Only after native proof inspect how existing CBPF named feature binding applies to creation features. Any extension of its cut-only public contract requires explicit design approval. Aim for a simple reusable plate model, not an engine workaround.
4. Qualify against current DEV before integration. The previous immutable snapshot/step0130 is rejected evidence; corrected current evidence must not be presented as a replacement of that snapshot. Resolve archival status separately before claiming completion. S131 remains separate.

Expected bodies Front/Rear/Both/None: 2/2/3/1. Screen 80 x 10 x 50 mm, plates 80 x 2 x 50 mm centered at Y=+8 and -8. Expected volumes 48000/48000/56000/40000 mm3. Default BOM should exclude an empty component with a suppressed feature; native command assembly.bom explicitly documents show_suppressed_parts for that case. Verify the observed result, not just visibility or table state.

## First observed result

Focused run [48151080072](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48151080072) passed on bb08b4b3e5eaa23650b413213619cbb25ad65f13. 1656 unit, 160 integration, 91 selected native tests passed; backend took 44.2 s. TEST-CONFIG-SC-OPTIONAL-COMPONENTS passed for all four rows including save/reopen, bounds, volume, physical mass membership, default BOM and STEP export commands. Artifact 16209909850 contains the observations. Initial run 48150779236 was blocked by one formatter difference, corrected before native execution. The pinned upstream BOM test `a_part_a_configuration_switches_off_leaves_the_bill_of_materials` (crates/engine/src/cmd/bom_tests.rs:321) independently documents the intended suppression of a component's only geometry feature. The new candidate checks the retained empty component/occurrence records explicitly and verifies fresh STEP imports, not just export success.

## CBPF contract boundary

The existing feature context, owner-local feature lookup and configuration table are the intended route. Currently `can_name` and `can_suppress` in ir/operations/history.py permit named cuts (and naming direct revolve joins), not a creation Box. The public feature context and ShapeIR enforce this restriction; automatic cut switches also use can_suppress and must retain their current contract. The translator already carries the named feature target into the native configuration binding. Proposed next design: allow explicitly named single Box creation features as explicit configuration columns using the same feature() and Assembly.configure() calls, without broadening automatic cut switches. No new method or pattern. The product contract is not yet changed or qualified.

## Iteration — native STEP round-trip and CBPF implementation candidate

Focused qualification [48151784444](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48151784444) passed at d0c5494939ddc6572f7216578ad4ffa2d2cf8ba4, including the fresh STEP imports for all four rows. The backend stage took 44.3 s; evidence artifact 16212165582. This is native feasibility evidence, not the public CBPF acceptance result.

Maintainer continuation: extend the existing named feature and configuration contracts for the direct single-Box component case. Keep automatic cut switches and the initial suppressed=True cut contract unchanged. Realize normal component geometry before activating the configured row. Reuse existing exact authored-to-native feature binding and native name allocation; no pattern or new public method. The example uses independent component definitions and a shared geometry helper, deliberately not a linked instance. Add source and native public-model checks before final acceptance. The single-Box restriction avoids claiming general occurrence or dependent history suppression.

The implementation candidate requires fresh focused qualification and complete Ready qualification before merge. The immutable rejected S130 snapshot remains unchanged. The previous Git tree request failed; reconstruct nonempty entries using individual blob SHAs and validate the resulting tree before advancing the issue branch.

## Focused implementation feedback

Run [48154270271](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48154270271) at 070abc92ac15d2b6b96c30bdd52008a7e1e699fe used the branch-owned configurations collection, not complete Ready acceptance. Unit: 1656 passed (11.29 s); source integration: 164 passed (2.86 s), including the four new source cases; API example check passed. Format failed on four files; static architecture reported an undeclared neutral BoxIR dependency and public/private ordering. Native execution was blocked by the existing prerequisites, not attempted. Correct the exact formatting, declare the three actual same-layer dependencies in the architecture inventory without weakening the assertion, and move the private helper below public functions. Repeat focused configuration qualification before considering complete acceptance. No native public-model success is claimed yet.

## Focused feedback and scope correction

Run [48154817988](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48154817988) at fb622df7e5b14e601e6bbc109c41f38a3cd81d38: static checks green, 1656 unit (6.86 s), 164 integration (1.75 s), 91 native passed and one failed (31.2 s, 468 deselected). The new public model compiled, built, saved and reopened; the Front row passed exact feature identity, body, placement, BOM and mass checks. Evidence screenshot then failed because required grid and axes arguments were omitted. Correct the call to match the existing screenshot interface. The other three public rows are not yet proven by this run.

Maintainer scope correction: STEP reimport and export are not acceptance requirements for S130. Remove them from both optional-component tests and the current verification specifications. Preserve historical observed results in this change record, not as requirements. Continue focused configurations qualification; no full Ready qualification until green. Record model-collections.yml parallel test classification for the S131 audit; do not modify that infrastructure in S130.

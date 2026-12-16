# P4 — Linear distance continuation after S180

2026-12-16. Design preparation, not a new numbered step or an accepted
implementation. Refs #947, #948, #1096, #1097, #1103, #1108 and #1109.
Current DEV product baseline `588815c1124291a36c5565bcba1ba570a7e0d726`
(S180 plus the merged closing verification). Permanent follow-up 49751609359 passed and its current manifest was
verified at 56988a8720a5770040fd6c435d4da02e44bfa21f.

## Input and existing approval

The original matrix remains the controlling input:
`solid.pattern.rectangular` and `sketch.pattern.rectangular`, particularly
R01/R02/R11/R12/R19/R20 and C10/C13/C14. The detailed original command
comparison and independent assertions are retained in #1106 sections
7, 30–37. Do not equate completion of R4 architecture correction with
full coverage of these rows.

The maintainer approved the existing one-direction distance spellings
on 2026-12-15 15:15 UTC conditional on one-to-one SolidCraft UI mapping.
The former S177 candidate #1097 was parked in favor of the architecture
corrections; retain its exact head
`e0b7c7a885f0601fd91d0b114ea064b8a4160052` and history.
Its old milestone, source baseline and qualification settings must not
be restored. The maintainer's continuation of the proposed functional roadmap
allocates this previously approved contract to S181; do not extend it.

| Form | Accepted now | Proposed continuation |
| --- | --- | --- |
| count + spacing | Shape, Sketch and root Component; signed nonzero spacing | Unchanged |
| count + extent | Shape and Sketch, linear | Unchanged except separately qualified applied omission |
| count + spacing_list | Not accepted | Shape and Sketch linear, positive cyclic gaps |
| spacing + extent | Not accepted | Shape and Sketch linear, positive pitch and extent, optional copy_at_end |

The original remains part of the count. Derived count is not an authored
parameter. No new method or public distance class. Positive list gaps
and derived spacing are distinct from signed ordinary count-spacing.
No change to the existing count limit, units, rectangular two-axis API,
root occurrence modes, path/circular contracts or automatic suppression
scope. In particular do not interpret a measured sketch retirement as
a persistent construction-mask promise.

## Exact direct capability evidence

The pinned SolidCraft 0.61.0 upstream tests and #1096 already establish
the relevant behavior. The final direct research run
[49571586659](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49571586659)
at d388fe48 passed 60 cases (52 pattern, eight extrusion-side cases).
Only the pattern subset is relevant to this proposed slice. Earlier
runs prove cyclic wrap, start/center/reversal, selected profile replay,
applied logical skip identity, fractional boundary handling and invalid
input atomicity. Read the actual independent oracles at
[research revision 07c9719a](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/07c9719a7d63ba1dc8b81663d414df788a42bd88/docs/notes/research/p4-count-extent-boundary.md).
Retain failed fixture and formatting history. These are direct
SolidCraft experiments, not qualification of the parked CBPF draft.

## Actual source reconciliation

Compared the old draft and accepted current DEV against their common
base 08318a3c. The parked implementation touches eleven product files;
six have also changed in accepted S177–S180. This is a material source
integration difference, not a reason to run another design audit.

| Existing owner | Required continuation |
| --- | --- |
| ir/pattern_quantities.py | Extend the existing shared initial quantity/station owner. Do not restore the old sketch-owned distance helper or replace signed spacing with positive-only validation. Reuse pattern_count, pattern_scalar, grid_origin_index and physical_reversal where applicable. |
| ir/shape.py and ir/sketch_pattern.py | Preserve the S179 seed refusal and existing source/ownership checks. Reconcile authored versus derived counts without inventing a count parameter. Keep literal/parameter intent and current serialization for accepted forms. |
| frontend/bodies/shape.py and frontend/sketch.py | Apply only the approved optional count/list/extent forms; preserve existing methods, source selectors, diagnostics and automatic suppression restrictions. No per-distance executor. |
| backend/solidcraft/commands/pattern.py and translators | Extend the accepted rectangular_row_fields helper. The old draft's separate pattern_distance.py helper would duplicate current first-row serialization; reuse one existing owner and keep exact command fields. Preserve occurrence serialization and signed authored direction/reversal. |
| backend/solidcraft/pattern_sources.py | Empty applied-repeat classification must use the same initial original-inclusive quantity, including derived count, not assume a stored count exists. |
| backend/solidcraft/pattern_alignment.py | Preserve the accepted effective reversal and initial physical-index semantics. A logical omitted slot is not a permanent flattened index or a moving endpoint selector. |
| backend/solidcraft/sketch_grid.py and ir/profile_selection.py | Current grid binding projects measured circles and divides by absolute pitch. Nonuniform initial positions require matching to expected physical stations; keep exact observed curve IDs and independent axis checks. Profile selection still permits the original. Reject ambiguous matches and mismatched geometry. |
| ir/parameter_units.py | Existing tuple traversal and field roles must retain length for every gap and extent, and unitless count; no second parameter registry. |

Reuse the existing body/feature/sketch execution paths and material
ledger. New modes are inputs to the same operation, not new operation
classes or source eligibility paths. Do not broaden exact applied
target/tool exceptions. The previous branch must not overwrite
accepted S179/S180 contracts or closing regression tests.

## Proposed acceptance sequence

1. Confirm the new step allocation, current DEV and unchanged approved
   public scope. Record the change and independent expected results
   before modifying product source.
2. First implement the shared initial quantity/station computation.
   Check five valid forms and invalid combinations, cyclic gaps beyond
   a full cycle, count one, sign and reversal, parameter identity,
   units and total count including optional endpoint. Preserve all
   current accepted diagnostics and test cases.
3. Extend the existing authoring and first-row command fields.
   Assert no synthetic count parameter or frozen spacing expression.
   Use actual existing body, applied-feature and sketch sources.
   Reject invalid input before mutation; preserve original identity.
4. Integrate exact measured grid binding and applied omission/profile
   selection. Check start and centered reverse, surviving logical
   slots across resize, original selection, unchanged unrelated
   witnesses and no dynamic endpoint selection promise.
5. Exercise the existing adapter and public authoring test owners.
   Include independent positions, closed material volume/bounds,
   command fields, saved edits and reopen. Check legacy signed count
   spacing, original refusal, root Component and all S179/S180
   regressions. Use focused feedback before full exact Ready.
6. Review the actual source delta against the accepted shared owners;
   document public behavior, remaining scope and changelog. Integrate
   only through existing exact acceptance and owner merge policy.

## Explicit non-scope

Mixed two-axis distance modes and extrusion extents have independent
research, but their public contracts are later decisions. Existing
root Component modes, expanded resource limits, path/circular modes,
new source families, dynamic role composition, upgraded runtime and
MAIN promotion are excluded. This preparation changes no product
source or acceptance gate and does not claim a new feature is qualified.

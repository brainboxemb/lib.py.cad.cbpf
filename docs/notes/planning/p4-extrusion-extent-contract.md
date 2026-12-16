# P4 — Independent extrusion extents

Design for review, 2026-12-16. Refs #947/#948, #1096, #1113.
Base: S182 integrated DEV 8794bff5c0668596fc57432edad0c0ee6ffb0927.
No new milestone allocation or public API approval inferred. S182 permanent
acceptance remains independent. R1–R5 are closed.

## Objective and existing scope

Deliver the remaining feasible extrusion distance modes as one functional
package. Preserve existing scalar signed distance, explicit direction,
symmetric total thickness, literal signed interval, selected profiles,
finite material operations and same-support through-all cut. Do not revisit
material result ownership, taper, sketch topology or placement architecture.

| Mode | Current CBPF | Proposed disposition |
| --- | --- | --- |
| Signed scalar / explicit direction / symmetric | Supported | Regression only |
| Independent finite signed bounds | Literal only | Extend both bounds to expressions |
| Through-all on same support | Supported | Regression only |
| Finite / through-all on opposite sides | Missing | Direct fixed-target feasibility established; qualify both orientations |
| To Next | Missing | Pinned upstream replay assertion exists; verify exact CBPF target and result demand before public exposure |
| To Object | Missing | Inspect pinned schema, selected reference and saved-edit behavior; do not assume same as To Next |
| Independent start reference | Partial existing attached sketch placement | Separate genuine start-offset/reference intent from already supported sketch placement; include only if directly supported by the same extent contract |

The final scope review should cover the remaining relevant UI modes, not
allocate a milestone per field. Retain any unsupported mode as a specific
evidence-backed boundary, rather than claim parity.

## Candidate public contract (not approved)

Preserve the existing signed tuple convention. Prefer widening its two
entries to Scalar, rather than adding a second finite-distance syntax:

```python
sketch.extrude((-back_mm, front_mm))
```

For mixed finite/unbounded and reference modes, review a side-local
representation using the same ordered (lower, upper) convention. One
candidate is an explicit typed ThroughAll extent value in the appropriate
tuple entry, rather than an undocumented None or numeric infinity. The
actual public spelling, direction semantics of reference extents and whether
a dedicated extent value is needed must be reviewed together. Preserve
through_all=True unchanged; no implicit change from its current negative
support-normal direction. Do not allow through-all to create an independent
infinite body. Do not silently broaden material participants.

## Evidence and concrete owners

The retained #1096 direct probes at
07c9719a7d63ba1dc8b81663d414df788a42bd88
(tests/integration/backend/solidcraft/test_extrusion_extent_boundary_probe.py)
cover four finite and four mixed cut witnesses: positive/negative primary
direction and initial opposite distance 0/nonzero. They retain original
feature identity across independent parameter changes and cold reopen.
Run 49569503938 passed 46 total direct cases including the two new
zero-initial mixed sides. This is backend feasibility, not CBPF acceptance.
The mixed cut is on an explicit selected Stock, with a sketch at z=10 and
unaffected Above/Below bodies; the direct probe bypasses the mixed planar
root guard, not a proof of the public same-support authoring contract.

The original audit section 8.3 (revision
71216210cf6db52f4c117e7ad00c58a73ecfb252) cites pinned 0.61.0
extrude_convention_tests.rs:36–51 (symmetric total), 221–242 (mixed
through-all/finite), and 655–683 (To Next recomputes when a slab changes).
The last case is an upstream assertion, not an independently run CBPF test.
Inspect the actual To Object command fields and explicit target identity
before selecting an API. No SolidCraft upgrade.

| Existing owner | Design impact |
| --- | --- |
| frontend/sketch.py and the existing profile extrude entry | Preserve public signatures except reviewed extent inputs; convert both finite tuple values with existing dimension conversion |
| ir/extrude.py ExtrudeIR | Keep authored_interval as the single signed finite interval owner; validate evaluated initial bounds, retain expressions; bounds remains numeric inspection only; serialize tuple entries individually using dimension_dict |
| ir/parameter_units.py | Confirm each authored bound/reference offset receives the existing length unit role; no new parameter registry |
| backend/solidcraft/translators/extrude.py | Current tuple path uses intent.bounds() and drops the zero-side field. Lower authored expressions instead. Retain a zero-initial symbolic second side; only omit a genuinely fixed zero. Preserve existing scalar and symmetric command behavior |
| backend/solidcraft/commands/extrude.py ExtrudeCommand | Current distance2 is float only; widen to expression string where required. Independent unbounded side fields must be emitted only for the selected mode and mapped using measured direction semantics |
| Existing material and reference owners | Preserve exact tool/target identity, attached sketch rules and scalar/aggregate restrictions. Inspect all through_all, bounds and authored_interval consumers before changing contracts; reject unsupported standalone/datum/lettering/taper combinations explicitly |

## Acceptance and ordered implementation

1. Reconcile command schema, UI modes, exact fixed-target support and
   To Next/Object behavior against the pinned upstream code and #1096.
   Record reviewed API, mode eligibility and remaining bounds in the
   change-first record before product implementation.
2. Implement all approved extent inputs through the existing frontend,
   IR and command path. Add cheap validation, unit-role, serialization
   and parameter-expression tests. Preserve literal payload compatibility,
   existing signed distances, symmetric total, direction conflict diagnostics,
   and current text/taper restrictions.
3. Exercise finite and mixed extent composition with neutral IR adapter
   tests and representative public source integration. Use independent
   geometric oracles, explicit participant and source identity.
4. Qualify any selected reference mode with exact saved-reference and
   geometry replay; do not replace it with a frozen initial scalar.
   Full package acceptance and one immutable milestone after review.

| Witness | Independent expectation |
| --- | --- |
| Finite sides, radius 5, first=10 second=4 | Positive direction: z=-4..10; negative: z=-10..4; volume=350*pi mm³ |
| Independent edits | first 10→17, second 4→7 then restore; volume=25*pi*(first+second); unchanged feature and witness |
| Symbolic zero side | Initial thickness 10; second 0→7→0; preserved expression and feature, no silent field omission |
| Mixed cut | Stock 40×40×height, sketch z=10; cut depth h/2-10+finite (positive) or h/2+10+finite (negative); for the measured disjoint boundaries V=1600*h-25*pi*depth |
| Mixed cut edits | height 40→50; finite 5→8 or 0→8 then restore; exact Stock identity, Above/Below each 800 mm³ untouched |
| To Next | Reproduce pinned changing-slab witness and compare against fresh model geometry; exact target policy and no-hit refusal required |
| To Object | Verify selected object identity and recomputation after its edit, both orientations as supported; invalid/missing reference rejection |
| Negative cases | reversed/nonspanning or both zero bounds, conflicting direction, incompatible mode or operand, invalid references, no mutation on definition refusal |

## Forward design queue — functional differences only

Use the completed audit #1106, not a new inventory or architecture
program. No numbering after the current P4 package is assigned here.

- Public sketch constraints: first expose the accepted internal S147–S153
  relation and driving dimension subset using existing source identities.
  Audit sections 22–23 distinguish existing coincidence, point-on-curve,
  horizontal/vertical, parallel, line/round equality and connected tangent
  from missing midpoint, collinear, general tangent, line-round perpendicular,
  symmetry and other distinct roles. Do not rebuild the solver or infer
  general driven dimensions. Verify public authoring, independent edits and
  downstream profile geometry as one functional family.
- Associative construction and projection: reuse existing construction
  planes and cardinal/reference owners. Sections 13–14 identify actual
  additional reference intent: face-relative offset/midplane, three-point
  plane, line/point and tangent plane, selected point/axis construction,
  sketch projection/link. A fixed frame is not proof of associativity.
  Exact subset to be reviewed before allocation; do not reimplement
  existing Plane.move/rotate.
- New profile/path solid operations: section 8.3 identifies Sweep, Pipe and
  Coil as missing public feature candidates; face-based Loft is a separate
  extension of existing Loft. Group by actual shared profile/path/axis
  semantics and pinned engine evidence rather than create a generic new
  feature framework.
- Existing material/occurrence blockers #1030/#1032/#1033 remain separately
  recorded; do not reopen R1–R5 or promise unsupported combinations.

# P3 — Ordinary patterned Boolean tool: first implementation checkpoint

Refs #483, #995, #948 section 14, S154 accepted result roles and
S157 candidate #1010. Design preparation only. Do not start the
dependent implementation before S157 permanent acceptance and exact
archive. The public extension requires review; this is not a new
accepted step, nor permission to change product source.

## User-facing intent

The author should be able to construct an ordinary patterned tool and
combine it with the receiver without selecting a feature:

```python
from cbpf import Anchor, Box, Cylinder

plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
seed = Cylinder(d=4, h=8, anchor=Anchor.BOTTOM).move(-20, -5, 4)
posts = seed.rectangular_pattern(count=(3, 1), spacing=(10, 20))
model = plate + posts
```

For subtraction, the seed enters at Z3 with height 5, and the same
layout forms three blind pockets. Retain the authored
BooleanIR(left, right=BodyPatternIR(...)) unchanged, including public
serialization. This is different from explicitly repeating an applied
feature. The author need not learn the backend lowering.

First candidate: an unnamed, unannotated, unshared direct CylinderIR
seed, ordinary unshifted rectangular BodyPatternIR, original-inclusive
count, start/start alignment, false/false reversal, no omissions; exact
same-owner single solid receiver, join or cut only. Cylinder placement
and dimensions remain symbolic where already supported by the direct
primitive route. The next checkpoint can add exact face-attached
annular extrusion join, which is the Pi enclosure witness; do not
assume its nonconsuming face owner dependencies are identical to the
detached cylinder. No new public class, no general member API, no
arbitrary disconnected union, no intersection, no patterned receiver
or nested tool patterns. Other supported terminal body patterns and
explicit feature patterns remain unchanged.

## Implementation boundary in the current source

S154 provides PlannedCommand.result_role with terminal_pattern versus
variable Boolean and single material results. Do not remove the
terminal-pattern operand guard or mark all patterns as single results.

1. In plan_boolean, before realizing an ordinary right-hand pattern,
   validate the exact authored shape/seed, operation, position and
   demand for independent identity. Reuse the existing direct cylinder
   lowering through context.apply_primitive(seed, parent, operation,
   receiver). Do not build an artificial BooleanIR or a rewritten
   public model. An eligible receiver's final plan is one seed material
   operation followed by a feature pattern; no independent Tool, no
   Combine participant list, no expanded authored copies.
2. Extract only the existing quantity-to-command emission from
   plan_pattern. Accept the already resolved source index and exact
   feature index tuple; retain the same alignment, direction,
   spacing/count expression handling and PatternCommand. Normal
   plan_pattern still resolves and validates explicit authored sources.
   Mark the seed PlannedCommand(pattern_source=True) when it is emitted
   (use a narrow existing-plan operation, not a feature registry). The
   emitted pattern has target=seed_index and feature_sources=(seed_index,).
   Runtime observes the real feature identity through the existing
   response and ledger. Do not predict a name or query body geometry
   to identify the feature.
3. Preserve final receiver presentation/name and subsequent supported
   material operations. Do not register the seed as an authored
   operation or register the generated pattern as a native realization
   of the entire Boolean for explicit feature selection. Reject named
   feature, suppression switch, or selected-operation demand on this
   newly composite Boolean until a later exact-span contract exists;
   no silent binding to just the last feature. Existing _realize
   annotates the final command and binds requested feature spans, so
   reject those demands before bypassing tool realization.
4. Keep source validation independent of actual parameter values except
   existing scalar validation. Count one still emits a pattern feature
   so count growth is editable; do not optimize it away. No fallback
   after a failed kernel command and no new connectivity algorithm.

## Exclusivity check — important distinction

_CopyPlan.seen is a deduplicated visited set. Its copy dependency map
detects explicit copies, not all other uses of the same handle. An
ordinary patterned Boolean may not consume/reinterpret independent
seed or pattern identities that another root or operation needs.

Use one read-only identity-use inventory of the existing authored
model before lowering. Count incoming references (root entries and
dependency edges) by object identity, not equality or serialized
geometry. For a first conservative scope require exactly the Boolean's
right reference to the pattern and the pattern's source reference to
the seed, with no other independent authored use. Also account for
shared ancestors: a Boolean or higher material subtree reused in
multiple roots can be realized twice despite one immediate edge.
Propagate saturated use counts (0, 1, 2+) along material dependency
edges or explicitly reject a shared material ancestor in the eligible
chain. Stop expansion at visited nodes only after recording each edge.
Do not globally reject other immutable shape reuse; restrict the
check to the candidate.

The existing presentation_owners traversal demonstrates dataclass
field and tuple walking by identity; it is not itself a use counter.
Inspect explicit nonmaterial references to candidate pattern/seed
(e.g. Face/Reference.owner, placement, projected sketch source,
configuration, copied root, named source). For the first cylinder
slice, a conservative additional reference is a refusal, not an
excuse to drop it. Keep owner validation in the existing planner and
respect component/placement boundaries before performing any
transformation. Do not invent a persistent graph or runtime registry.
Use a focused helper local to planning; verify by tests. For the later
attached extrusion case, the sketch's exact support reference to
the left receiver is expected and nonconsuming, not independent
ownership of the tool; its presence is not grounds to waive exclusivity
of the seed or pattern.

The current _realize_geometry computes owner-relative positions and
checks terminal result roles; keep existing numeric/symbolic placement
rules. For a translated ordinary Boolean beyond the already proven
direct unshifted case, retain refusal until a witness covers it. An
independent copied receiver can only be admitted if its already
supported result is exactly one live solid; no new copy semantics.

## Verification plan before implementation

| Case | Expected observation |
| --- | --- |
| Source IR of ordinary join and cut | Unchanged Boolean with ordinary pattern tool, no authored synthetic feature selection |
| Direct cylinder join and cut plan | Box creation, one receiver-bound CylinderCommand, one PatternCommand with exact seed index; no Combine or tool creation |
| Explicit applied equivalent | Same command quantities/feature binding; no change to explicit API |
| Count one at initial generation | Pattern command retained with count one, one original; no independent tool |
| Pattern or seed also listed as root | Explicit refusal before CAD execution |
| Same pattern reused in a second Boolean | Refusal even with equal dimensions or different receiver |
| Seed reused elsewhere, including via explicit copy | Refusal; do not alter its independent identity |
| Shared ancestor reused in two roots | Refusal for the new lowering; test that unique incoming tool edge alone is insufficient |
| Equal-valued distinct seeds | Do not confuse distinct identity with sharing; each independently eligible |
| Candidate tool with name, operation/feature annotation, material or appearance | Refusal; no discarded metadata |
| Named or selected composite Boolean, configuration suppression | Refusal rather than bind only final pattern |
| Unsupported mode, reversal/alignment, translated tool set, pattern as receiver, intersect | Existing terminal boundary remains |
| Existing terminal independent body pattern | Unchanged material set and result role |
| Follow-up ordinary cut on completed result | One valid receiver, seed and repeat retained; no implicit selection of new Boolean |
| Owner-local case and foreign use | Owner-local single receiver only; foreign references remain refused |

Measured cases: plate X0..60, Y0..40, Z0..5 with r=2 seed at
(10,15), join starts Z4 and H8, cut starts Z3 and H5. For N disjoint
stations fully inside the plate in plan, independent volume is
12000+N*4*pi*(H-1) for join or 12000-N*4*pi*2 for blind cut
(H>=2). Verify one closed Plate, exact original and generated cylinder
axes, bounds and top/pocket bottom. Parameter count initially 1 and 3;
3→4→2→1→3, pitch 10→12→10, height edits/restoration, save/reopen
after each count change. Use actual feature names returned from command
and timeline inspection, compare with the explicit applied witness.

Existing evidence 49026508003 establishes this applied route for the
same cylinder geometry. Static tool-name Combine failed dynamic growth
in 49025642770 (extra Tool (4)); never use that route as a fallback.
Disjoint station edit 49026671057 returns an explicit SolidCraft
separate-pieces warning on join and a no-material warning on cut,
even when errors=[] and one body name. Retain engine diagnostics and
the connected-solid union scope; do not claim that one closed name
proves connectivity. No general warning rejection or geometry
classifier. Preserve ordinary cut no-overlap behavior. The later
attached case 49026984261 independently verifies annular floor and
bore geometry including count, height, pitch and shell-wall changes.

Acceptance requires actual ordinary public syntax and neutral adapter
tests, documentation with honest scope, full Ready, permanent DEV and
immutable archive. Research is not an accepted implementation.

## Additional owner preflight review

The current neutral ModelIR.validate_owner enforces component/occurrence
identity and local placement order, but does not count ShapeIR identities
across component definitions. SolidCraft AssemblyExecutor.validate_plans
splits roots into local ModelIR groups, recurses into components and calls
ShapeTranslator.validate_copy_groups; that last check is specific to explicit
copies. A local count alone is insufficient for neutral models reusing a
tool across separately executed groups.

Perform candidate-specific exclusivity validation both in direct
plan_model calls and in the existing whole-assembly preflight, before
any CAD commands. Traverse actual component definitions' authored
material roots once (linked OccurrenceIR and placement actions do not
instantiate extra authoring uses). Count ShapeIR material paths with
saturation at two: on first or second visit propagate through
material_dependencies, on further visits stop. This handles shared
ancestors without exponential expansion. Count references to the
candidate seed and pattern in other fields separately; do not propagate
a nonconsuming Face.owner reference as another material path through its
receiver history. The completed Boolean may still serve as later face
support. AttachmentIR and AlignmentIR are placement boundaries with
explicit child and support dependencies; unlike _CopyPlan.collect,
the exclusivity audit must account for references to the candidate.
A linked occurrence is not a second independent seed use. No mutable
state should persist in the translator between model executions.
Preserve existing ordinary immutable reuse elsewhere.

Add direct neutral tests for a shared seed between component definitions,
between two root groups separated by an occurrence, a support reference
to a candidate seed, and a linked occurrence of an eligible component
definition. Distinguish frontend ownership from backend plan invariants.
The direct response validator still accepts variable result inventory
for primitive material operations. Applied feature pattern requires
exactly one retained target. Do not replace these separate checks or
assert connectivity from identity. Require a single remaining material
receiver for the new bounded pattern-tool case; split and empty results
remain deferred without altering ordinary unpatterned cut behavior.

## Checkpoint allocation proposal

Proposed S158, Change 0426, subject to acceptance of S157 and scope
review: ordinary patterned direct Cylinder join/cut. This is a public
behavior extension but does not change public signatures, neutral IR,
serialization, production SCPF, runtime version, or existing working
model syntax. The user-facing syntax is the #483 request above.
Use the existing pinned production comparison; production Forge does
not establish this ordinary pattern-tool contract. Do not assign the
active step before approval.

Keep the attached annular extrusion as the next independently accepted
step. Its exact face-owner dependency must remain an extrusion support,
not a new independent body creation or a numeric face-height guess.
The desired Pi example uses a shelled body, two concentric circles,
and one subsequent ordinary rectangular tool Boolean. The existing
applied witness proves the target CAD operations, but not the ordinary
authored dependency lowering. Do not treat it as already supported.

New overlap evidence #1011 / 49090012683 passed all four cases:
three overlapping cylinders via fixed-membership Combine and via
applied feature repeat, join and cut. Applied edit sequence pitch
3→1.5→6→10→3, count 3→4→1→3, including triple overlap, independently
measured volumes and sections, saved reopen. No diameter/pitch ratio
restriction is necessary for this measured collinear case. Static
Combine is still not associative when count grows. The extra witness
for an original cut outside the receiver is separate; its result must
be recorded before general no-overlap seed behavior is claimed.

The outside-original-cut witness also passed, #1011 run 49090194297:
both initial count one and three, with the original cylinder entirely
outside Plate and later stations wholly in material. Count one
preserves the unchanged Plate and the editable cut/pattern features;
count growth, reduction and pitch edits retain the predicted pocket
volumes and saved reopening. Do not introduce a requirement for
initial seed intersection for this measured cut subset. The
connected-solid join limitation remains separate.

S157 permanent and archive are verified: DEV f4afab58, primary
49089796261, snapshot/step0157 7cde17ec with matching tree d95016e0.
The prerequisite is met; S158 remains a scope proposal before
implementation. Review #1012 records the next checkpoint.

## S158 implementation feedback (2026-12-13)

Candidate #1013 (Change 0426) implements the bounded direct cylinder
ordinary-pattern operand without changing authored serialization.
Focused source run 49092726712 passed 1786 unit, 479 integration,
7 architecture and API checks; run 49092903848 passed all 11
measured adapter and public cases. The candidate is Ready at
b2323793, with full acceptance run 49093065899 not yet established
at this checkpoint. The actual first-slice initial seed placement
is literal: public symbolic move creates BodyMoveIR rather than a
parameter-bearing ShapeIR.position. Editable diameter, height and
both pattern counts/pitches are measured, and the symbolic moved
seed is explicitly refused. This corrects the earlier broad wording
about symbolic placement; it is not permission to evaluate moves.
Separate BusPrint-oriented research #1014 run 49092818645 proves
symbolic cylinder/sphere applied repeat feasibility at SolidCraft
command level (2/2). Review the shared authored-source lowering
separately under #475. S159 design preparation is in
[p3-ordinary-attached-pattern-tool.md](p3-ordinary-attached-pattern-tool.md).
Neither proposed extension is implemented by this record.

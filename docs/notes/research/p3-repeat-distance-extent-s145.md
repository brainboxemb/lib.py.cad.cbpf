# P3 — Pattern distance and extrusion extent review

Issue #947, design preparation only; baseline accepted S145 plus
documentation closeout `db63667b8b087677d0a3cd012f59c7aefead1942`.
SolidCraft 0.61.0 at `4779e45a4dc7e81bded1b43a708281fc55cd3988`.
No new syntax, numbered milestone or implementation is approved here.

## 1. Current public and neutral behavior

| Operation | Existing contract | Explicit gap |
| --- | --- | --- |
| Shape.linear_pattern | Original-inclusive scalar count and spacing, fixed Axis/Vector, start/center/end, reverse, feature-source group and omissions | Count+extent, spacing+extent, cyclic gap list, associative direction |
| Shape.rectangular_pattern | Count pair, one spacing or pair, principal Plane axes, per-axis alignment/reversal, omissions | Per-axis independent distance modes and arbitrary associative axes |
| Shape.circular_pattern | Count, angle, axis direction through owner origin, alignment/reversal, omissions | Offset/reference axis and additional angular distance modes |
| Shape.path_pattern | Count, scalar spacing, closed unrounded principal-plane contour, identical orientation | Other path/extent/orientation options; path references beyond qualified contour |
| Sketch linear/grid | Scalar per-axis count/spacing and fixed local directions; limited initial suppression and auto_suppress | Distance modes, associated picked guide, dynamic membership semantics |
| Sketch circular/mirror | Fixed local center or principal local axis; original/copy membership is documented separately | Associated moving center/line, other source/reference cases |
| Extrude | Signed scalar, symmetric total distance, fixed signed interval spanning zero, attached through-all without distance/dir | Independent sides, start offset, to-next/to-object, mixed finite/unbounded modes |

Do not merge sketch and body pattern classes or equate their selection
handles. Their distance semantics can be common where equivalent,
while geometric source types, membership, suppression and owner
references remain distinct.

Existing [BodyPatternIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/src/cbpf/ir/shape.py#L983-L1165)
stores counts, spacing, fixed directions, angle and operation refs.
[RectangularPatternIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/src/cbpf/ir/sketch_pattern.py)
stores per-axis scalar distance fields; the existing shared
grid-index validation and SolidCraft alignment/skip mapping already
define original-inclusive order. The solid planner currently calculates
expected count as the product of evaluated counts. An extent-driven
count and a nonuniform list therefore require explicit cardinality and
suppression decisions, not only passing new command fields through.

[ExtrudeIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/src/cbpf/ir/extrude.py)
validates signed finite distances and returns an authored interval.
Direction.BOTH means total distance, divided equally between the
two sides. Through-all explicitly excludes distance/direction, and
requires a face/cardinal datum sketch. Existing serialized values
and diagnostics must remain stable.

## 2. Concrete upstream evidence

| Scenario | SolidCraft assertion | CBPF evidence / remaining work |
| --- | --- | --- |
| C10 solid gap list | [rectangular_pattern_spacing_list_saves_reopens_and_follows_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L1018-L1051): count=4, repeating gaps [gap,2gap], positions 0/10/30/40 then 0/20/60/80 after reopen; unit conversion and undo/redo. | TEST-SOLPAT-NATIVE-EXAMPLES covers scalar spacing and count edits, not gap list. |
| C14 sketch distance modes | [rectangular_spacing_extent_and_list_place_copies_by_their_gaps](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs#L965-L1045): spacing 30/extent 80 yields 30,60; copy-at-end adds 80; extent 90 no duplicate end. Count/list repeats gaps, center alternates sides; directions independently configured, guide retains distances, reopen and malformed offset refusal. | TEST-SKPAT-NATIVE-UNEQUAL-PITCH, TEST-SKPAT-AUTO-EDIT-DOMAIN and TEST-SKPAT-NATIVE-SUPPRESSION cover bounded scalar grid and automatic suppression, not these new distance modes. |
| C16 mixed sides | [through_all_on_either_side_with_a_distance_on_the_other](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs#L221-L242): 40³ box, sketch z=10, radius 5, through-all + 5 opposite, removed depth 15 or 35 according to direction. | TEST-EXTRUDE-EXTENT and TEST-EXTRUDE-INVALID cover current interval and refusal. |
| C17 to-next dependency | [extrude_to_next_follows_the_body_it_ends_on](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs#L655-L677): two 10×10 posts reach slab at z=50,60,70 and undo to 60; volume 100*z each matches fresh rebuild. | No current to-next public contract. Requires result/ownership review for two new posts before exposing full feature repetition. |

## 3. Initial independent test scenarios

Use existing unit/adapter/public test layers, not a new pattern
engine. Preserve legacy syntax and unit semantics.

| Case | Expected result |
| --- | --- |
| D01 count 4 spacing 10 | Original plus three copies at 0,10,20,30; existing behavior. |
| D02 count 4 extent 90 | 0,30,60,90; total extent between first and last. |
| D03 spacing 30 extent 80 | 0,30,60; no implicit last copy. |
| D04 same plus copy-at-end | 0,30,60,80; surviving early copies retain identity. |
| D05 spacing 30 extent 90 + end | 0,30,60,90; no coincident extra end. |
| D06 count 5 gaps 10,20,30 | 0,10,30,60,70; repeat gap list. |
| D07 centered same gaps | 0,10,-10,30,-30 in logical order; reverse changes side order. |
| D08 count 5 extent 80, centered | 0,20,-20,40,-40; preserve original. |
| D09 rectangular mixed axis modes | x=0,10 and y=0,20,40; exact six combinations. |
| D10 omitted second-axis spacing | Compare sketch fallback to effective first-axis spacing, not its raw input. |
| D11 symbolic list edited 10→20 | 0,10,30,40 → 0,20,60,80; saved edit/reopen. |
| D12 selected guide | Unit vector (0.6,0.8), gaps 5,10 give displacements (3,4),(9,12); guide motion preserves distances. |
| D13 extent-driven count shrinks/grows | Define surviving logical member mapping and suppression; no index shift substitution. |
| D14 invalid gap/extent/empty list | Refuse before mutation; explicit unit/direction diagnostics. |
| E01 scalar signed extrusion ±10 | Signed interval and existing behavior unchanged. |
| E02 Direction.BOTH total 10 | [-5,+5], not [-10,+10]. |
| E03 fixed interval [-3,+7] | Total 10, independent asymmetric sides; existing behavior. |
| E04 through-all positive plus finite 5 | 40³ box, radius 5, sketch z=10: removed depth 15, volume 64000−375*pi. |
| E05 through-all negative plus finite 5 | Depth 35, volume 64000−875*pi. |
| E06 to-next slab z=50→60→70 | Each post volume 100*z, exact dependency and member identity; compare fresh build. |

D02–D14 and E04–E06 are proposed cases, not implementation claims.
A shared neutral distance/extent representation should preserve
authored expressions and units, not evaluated offsets. Keep generated
member identity and suppression distinct from the numerical distance
formula; leave engine-specific command names out of the neutral IR.
Decide the new extent semantics and exact public syntax before
implementation. Start with one bounded family rather than all
pattern, extrusion and reference options at once.


## 4. P4 preparation at accepted S168 (2026-12-15)

The revised program calls this package P4. S168 is accepted and archived
at d6a720b2; DEV 3ae4d9e458fe31ddd10059136998335bc7469843 includes its
retrospective. This review does not change the active step, override
P3 result/ownership decisions, or approve any new public syntax.
The current Scale pivot proposal remains under #1048/#1071.

Re-read the current implementation rather than assuming the S145
inventory describes all result roles:

| Owner at S168 | Relevant current contract | P4 impact |
| --- | --- | --- |
| BodyPatternIR, ShapeTranslator and translators/patterns.py | Original-inclusive counts, scalar spacing, exact feature spans; bounded rectangular whole-set source followed by circular repeat | Distance mode must be independent of result role and feature selection. Keep the existing complete-set producer binding. |
| PatternCommand | Initial evaluated count for effect validation, observed member tuple for complete-set validation, producer feature name for its command | Derive the initial count for extent-driven spacing; never use its initial members as a replay participant list. |
| RectangularPatternIR and translators/sketch_pattern.py | 500-instance grid limit, signed scalar pitch, GridBinding with evaluated two-axis shape and physical station spacing | Different distance modes need explicit station semantics before selection/suppression. Do not silently interpret a nonuniform list as a uniform grid. |
| SketchPatternCommand | Observed curve bindings and initial copy count | Keep exact source/curve association separate from the distance formula; count growth/shrink is a replay obligation, not just initial validation. |
| ExtrudeIR and ExtrudeTranslator | Signed distance, total symmetric distance, literal two-sided interval, qualified attached through-all | Preserve the legacy serialized forms. Independent symbolic sides and associated/unbounded ends require an explicit extent contract, not arbitrary widening of the tuple. |
| ExtrudeCommand and fixed-target planning | Explicit sketch and target binding; second distance is literal; joint-cut fixed targets require finite first distance and exclude through-all | No implicit expansion to all bodies touched. A mixed finite/unbounded extrusion requires its own owner/effect acceptance. |

The pinned command descriptions were checked in
brainboxemb/tool.cad.reference at
2c1ea7427c6a9ed84403e22c4ba19b6f5832db22 under
reference/solidcraft/versions/0.61.0/describe:
solid.pattern.rectangular.json, sketch.pattern.rectangular.json and
solid.extrude.json. Both rectangular command families support the same
four distance modes (count_spacing, count_extent, spacing_extent,
count_list). The wire field names differ between sketch and solid
families. The solid command also offers geometry-driven reference1/2,
which is a separate association/ownership decision.

### Proposed bounded sequencing after the P3 boundary

1. **Count and extent, one rectangular direction.** This preserves the
   authored original-inclusive count and changes only the pitch formula.
   Prefer managed count_extent to freezing the initially calculated pitch.
   Count one must be explicitly tested: the conceptual formula
   extent/(count-1) is undefined there, even though no copies are needed.
   Preserve existing signed spacing conventions for existing calls;
   new extents are positive lengths. Prove count and extent edits,
   center/end/reverse alignment, count 1 to 4 to 1, stable early
   member identity where the underlying operation exposes it,
   exact initial effects and saved reopening. First verify simple
   independent body results, then the sketch and applied-feature
   subsets independently. Do not expand source-family eligibility.
2. **Count and gap list.** Distinguish logical order, physical order and
   source-member identity, especially for centered asymmetric gaps.
   An empty list or a nonpositive gap must refuse. Do not reuse the
   uniform GridBinding station calculation. Independently test repeating
   gaps, edit/reopen and both alignment/reversal combinations before
   profile selection or suppression is supported.
3. **Spacing and extent.** This is the first distance mode in which
   cardinality is derived from lengths rather than an authored count.
   Prove the exact-divisor boundary, optional end copy, original-only
   state, growth and shrink, maximum count policy, and whether the
   special end copy retains identity when it becomes a normal station.
   Do not assume the initial count or initial body/curve names remain
   valid. Keep unsupported selection and suppression explicit until
   logical membership has measured replay evidence.
4. **Extrusion extents.** Start with independent finite symbolic sides
   and then one finite/one through-all side on an explicitly selected
   target. Existing Direction.BOTH means total distance; do not
   silently reinterpret it as per-side distance. Start offsets and
   To Object/To Next are separate because they change datum semantics
   and may introduce a new source dependency or topology-driven extent.
   A To Next operation is not an implicit all-bodies material participant
   selection. Preserve exact owner and unaffected witnesses throughout.

These are proposed investigation boundaries, not allocated steps.
The existing 20 test-first scenarios remain the baseline. Add count-one
and end-copy transition witnesses to them; no additional framework or
public distance type is approved here. Compare existing production SCPF
behavior before proposing the final public contract. Do not begin P4
product implementation until the active P3 decision and accepted
milestone sequence permit it.


### Production comparison at pinned SCPF revision

Read production SCPF at 0baee90cba948910821673293c2c58b8c58673f5:
cadlib/src/scpf/frontend/{shape,patterns,sketch}.py and
cadlib/src/scpf/ir/operations.py. Production's rectangular applied-feature
and sketch pattern APIs require count and spacing; they have no extent
or gap-list option. Production shape patterns accept an explicit
applied-feature source, a direct positive integer Parameter and fixed
direction; their alignment vocabulary is left/center/right. Its sketch
pattern has the existing 500-instance bound and optional second pitch.
Production circular pattern additionally accepts AxisLine or a shifted
fixed origin; this is a separate compatibility gap from distance modes.

Production Sketch.extrude accepts a signed finite distance, sym=True
(total thickness), or Depth.THROUGH_ALL on an attached target.
Its ExtrudeIR has one distance, direction and through_all flag, not
independent finite or mixed sides. The CBPF existing literal interval is
already an extension. Consequently the proposed rectangular distance
modes and independent symbolic/mixed extrusion sides are extensions
rather than routine production parity. Keep existing CBPF syntax,
default alignment and result behavior; the production comparison does
not authorize changing them. Do not assign new public names or steps
without review.

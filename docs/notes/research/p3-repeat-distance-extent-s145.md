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

# Accepted milestone reviews

## Purpose and reading order

These reports describe what was delivered, how it was implemented,
what was verified, and how efficiently the work was performed. Read
the functional result and compatibility, architecture decisions,
verification, execution review and remaining limitations in that order.
The milestone snapshots and published build evidence remain immutable.

The 19 December 2026 retrospective repair ([#1129](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1129))
covers all 66 existing numbered-step reviews (S108–S184, with gaps) and
11 infrastructure reviews. Original reports remain available in the
[pre-repair Git tree](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/ca889fd316dba50254fba2f31808168fb34db7d4/docs/dhf/history/reviews).
Each updated step report links to its archived manifest and its immediate
predecessor's manifest and backend JUnit evidence in the
[pinned build tree](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/2af438b462796923bda7d83d504ba0325da3e1f4).
No absent historical review or unobserved interruption is invented.

## Qualification performance — what the history establishes

The original fresh qualification budget was 120 seconds
([Change 0296](../../changes/0296-pr-qualification-budget.md)).
The current maintainer objective is to recover approximately 180 seconds
first. Do not equate partial feedback or exact-evidence validation with
fresh full qualification.

| Historical reference | Full qualification (s) | CAD phase (s) | Interpretation |
| --- | ---: | ---: | --- |
| [S125 combined performance candidate](../../../notes/research/combined-test-performance.md) | 131.2 | 81.1 | Earlier 525-case scope, not the current suite |
| [S127 permanent](step0127-pattern-suppression.md) | 146.2 | 92.2 | 535 CAD cases |
| [S132 permanent](step0132-direct-test-selection.md) | 156.2 | 97.5 | 544 CAD cases |
| [S140 archived manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0140/manifest.json) | 169.0 | 116.1 | 622 cases, no separate review present |
| [S155 fresh Draft](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49074989560) | 189.8 | 129.9 | 698 CAD cases, SolidCraft 0.61.0 and four workers |
| [S155 archived qualification](step0155-selected-face-draft.md) | 301.7 | 219.5 | Same 698 cases and runtime; different hosted execution |
| [S174 archived qualification](step0174-shared-material-authoring-ownership.md) | 444.9 | 349.4 | Same 886 CAD identities as S173; matched-case median 1.46 |
| [S184 archived qualification](step0184-blind-hole-drill-points.md) | 368.9 | 292.4 | 964 cases; nine new drill-point identities |
| [S185 archived qualification](step0185-semantic-revolved-edges.md) | 360.8 | 280.6 | 971 cases; 962 common, matched median 1.03 |

The history shows two different problems: accumulated test workload and
large changes in the speed of matching tests. For example, S168 added
29 identities (46.5 summed case-seconds on that run) while the existing
cases were much faster than S167. S174 added no CAD identities and
nevertheless took 146.1 s longer overall than S173. At S184 the nine
new cases cost 17.4 summed case-seconds, while common cases grew from
859.3 to 1,038.1 summed case-seconds. These are concrete distinctions,
not an assertion that runner variation explains every regression.

For any later performance correction, record the changed CAD command
workload, exact case identities and observed durations before and after;
separate real workload reduction from host variation, scheduling and
reuse. Do not remove independent geometry or persistence obligations
to achieve a time target. The [S185 completion review](step0185-semantic-revolved-edges.md)
records the accepted permanent comparison and the open 180 s objective.

### How to interpret the table

- Total and CAD durations use the pinned step manifest's
  duration_seconds and checks.backend.duration_seconds respectively.
  The original workflow summary can differ slightly in elapsed boundary.
  Archived execution measurements are not later current/ evidence or
  adoption validation times. Reused evidence carries original execution
  duration; it does not prove a fresh run was executed again.
- CAD cases are exact backend JUnit testcase identities. The per-step
  reports distinguish common, added and removed identities, including
  possible renames or moves. The median ratio uses common cases lasting
  at least 0.1 s in both reports. It does not imply semantic equivalence
  or a causal performance change.
- Delta is the rounded difference from the immediate predecessor's
  archived qualification, even when that predecessor has no review.
  Summed case times, overlapping phase durations, workflow wall time,
  queue time and productive work time must not be added or conflated.
- A comparison does not reconstruct missing approval times, failed
  attempts, idle intervals or the precise cause of a slow host. Those
  original limitations remain visible in each report.

## Numbered milestone reviews

| Review | Full s | CAD s | CAD cases | Delta s | Common-case median ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| [S108 — native drawing](step0108-native-drawing.md) | 277.9 | 155.1 | 486 | +87.1 | 1.41 |
| [S109 — sheet cut pattern](step0109-sheet-cut-pattern.md) | 270.1 | 155.8 | 487 | -7.8 | 1.01 |
| [S110 — import paths](step0110-import-paths.md) | 223.1 | 122.5 | 487 | -47.0 | 0.80 |
| [S111 — test infrastructure](step0111-test-infrastructure.md) | 260.0 | 129.7 | 487 | +36.9 | 1.06 |
| [S112 — sheet metal components](step0112-sheet-metal-components.md) | 294.7 | 168.3 | 488 | +34.7 | 1.18 |
| [S113 — sheet physical cuts](step0113-sheet-physical-cuts.md) | 232.5 | 130.1 | 492 | -62.2 | 0.79 |
| [S116 — sheet consumer parity](step0116-sheet-consumer-parity.md) | 268.9 | 140.6 | 512 | +2.2 | 0.86 |
| [S120 — native hinge revolute](step0120-native-hinge-revolute.md) | 284.3 | 153.4 | 516 | -4.0 | 0.99 |
| [S121 — fixed sheet driver expressions](step0121-fixed-sheet-driver-expressions.md) | 198.9 | 98.5 | 516 | -85.4 | 0.69 |
| [S122 — semantic sheet edge selection](step0122-semantic-sheet-edge-selection.md) | 304.1 | 165.6 | 523 | +105.2 | 1.46 |
| [S123 — native exploded views](step0123-native-exploded-views.md) | 264.5 | 147.3 | 525 | -39.6 | 0.90 |
| [S124 — native backend simplification](step0124-native-backend-simplification.md) | 228.0 | 150.4 | 525 | -36.5 | 1.37 |
| [S125 — stabilization](step0125-stabilization.md) | 159.2 | 106.1 | 525 | -68.8 | 0.72 |
| [S126 — compensation](step0126-compensation.md) | 224.8 | 149.6 | 530 | +65.6 | 1.36 |
| [S127 — pattern suppression](step0127-pattern-suppression.md) | 146.2 | 92.2 | 535 | -78.6 | 0.66 |
| [S128 — construction planes](step0128-construction-planes.md) | 184.6 | 116.8 | 540 | +38.4 | 1.19 |
| [S129 — assembly configurations](step0129-assembly-configurations.md) | 182.9 | 116.4 | 541 | -1.7 | 0.98 |
| [S130 — component configuration](step0130-component-configuration.md) | 196.7 | 123.6 | 542 | +13.8 | 1.06 |
| [S131 — functional specifications](step0131-functional-specifications.md) | 188.8 | 116.9 | 544 | -7.9 | 0.95 |
| [S132 — direct test selection](step0132-direct-test-selection.md) | 156.2 | 97.5 | 544 | -32.6 | 0.81 |
| [S133 — signed principal axis](step0133-signed-principal-axis.md) | 243.6 | 153.2 | 544 | +87.4 | 1.59 |
| [S138 — solidcraft 061](step0138-solidcraft-061.md) | 237.5 | 152.5 | 579 | +10.5 | 1.08 |
| [S141 — applied operation selection](step0141-applied-operation-selection.md) | 285.0 | 201.7 | 622 | +116.0 | 1.60 |
| [S142 — direct feature mirror](step0142-direct-feature-mirror.md) | 196.3 | 139.2 | 625 | -88.7 | 0.67 |
| [S143 — recursive feature composition](step0143-recursive-feature-composition.md) | 255.0 | 182.0 | 639 | +58.7 | 1.26 |
| [S144 — multi command feature groups](step0144-multi-command-feature-groups.md) | 285.2 | 200.6 | 646 | +30.2 | 1.17 |
| [S145 — named cut generated rims](step0145-named-cut-generated-rims.md) | 294.6 | 219.1 | 650 | +9.4 | 0.85 |
| [S146 — combined worktop](step0146-combined-worktop.md) | 230.8 | 171.7 | 651 | -63.8 | 0.79 |
| [S147 — sketch entity references](step0147-sketch-entity-references.md) | 331.0 | 250.0 | 651 | +100.2 | 1.44 |
| [S148 — sketch driving dimensions](step0148-sketch-driving-dimensions.md) | 320.4 | 235.1 | 659 | -10.6 | 1.07 |
| [S149 — sketch geometric constraints](step0149-sketch-geometric-constraints.md) | 304.4 | 220.8 | 670 | -16.0 | 0.94 |
| [S150 — sketch arc construction](step0150-sketch-arc-construction.md) | 286.7 | 211.5 | 678 | -17.7 | 0.86 |
| [S151 — sketch path composition](step0151-sketch-path-composition.md) | 305.6 | 222.2 | 681 | +18.9 | 1.10 |
| [S152 — associative sketch references](step0152-associative-sketch-references.md) | 280.2 | 206.9 | 684 | -25.4 | 0.88 |
| [S153 — integrated sketch verification](step0153-integrated-sketch-verification.md) | 308.7 | 225.8 | 686 | +28.5 | 1.15 |
| [S154 — planned material results](step0154-planned-material-results.md) | 207.6 | 145.5 | 691 | -101.1 | 0.70 |
| [S155 — selected face draft](step0155-selected-face-draft.md) | 301.7 | 219.5 | 698 | +94.1 | 1.47 |
| [S156 — named profile face draft](step0156-named-profile-face-draft.md) | 335.1 | 252.4 | 703 | +33.4 | 0.99 |
| [S157 — drafted tool repeat](step0157-drafted-tool-repeat.md) | 251.2 | 180.2 | 709 | -83.9 | 0.79 |
| [S158 — ordinary pattern tool](step0158-ordinary-pattern-tool.md) | 363.9 | 280.0 | 720 | +112.7 | 1.27 |
| [S159 — attached pattern tool](step0159-attached-pattern-tool.md) | 231.5 | 172.1 | 725 | -132.4 | 0.66 |
| [S160 — symbolic cylinder repeat](step0160-symbolic-cylinder-repeat.md) | 349.5 | 265.2 | 729 | +118.0 | 1.55 |
| [S161 — symbolic pattern tool](step0161-symbolic-pattern-tool.md) | 333.9 | 256.3 | 741 | -15.6 | 0.89 |
| [S162 — material result architecture](step0162-material-result-architecture.md) | 319.1 | 231.0 | 750 | -14.8 | 0.93 |
| [S163 — joint cut](step0163-joint-cut.md) | 324.9 | 243.0 | 772 | +5.8 | 0.95 |
| [S164 — root occurrence pattern](step0164-root-occurrence-pattern.md) | 395.1 | 308.1 | 796 | +70.2 | 1.19 |
| [S165 — material partition](step0165-material-partition.md) | 271.6 | 207.5 | 801 | -123.5 | 0.72 |
| [S166 — material scale](step0166-material-scale.md) | 350.8 | 269.4 | 807 | +79.2 | 1.30 |
| [S167 — scale transform composition](step0167-scale-transform-composition.md) | 400.9 | 312.0 | 815 | +50.1 | 1.11 |
| [S168 — primitive scale](step0168-primitive-scale.md) | 283.1 | 217.5 | 844 | -117.8 | 0.69 |
| [S169 — associative scale pivots](step0169-associative-scale-pivots.md) | 446.9 | 356.1 | 864 | +163.8 | 1.40 |
| [S170 — oriented split retention](step0170-oriented-split-retention.md) | 458.4 | 367.1 | 871 | +11.5 | 1.02 |
| [S171 — retained side move](step0171-retained-side-move.md) | 284.3 | 219.2 | 876 | -174.1 | 0.67 |
| [S172 — independent split roles](step0172-independent-split-roles.md) | 299.1 | 234.2 | 886 | +14.8 | 0.97 |
| [S173 — material result planning](step0173-material-result-planning.md) | 298.7 | 232.8 | 886 | -0.4 | 1.00 |
| [S174 — shared material authoring ownership](step0174-shared-material-authoring-ownership.md) | 444.9 | 349.4 | 886 | +146.2 | 1.46 |
| [S175 — shared material transitions](step0175-shared-material-transitions.md) | 358.3 | 278.1 | 886 | -86.6 | 0.82 |
| [S176 — linear pattern extent](step0176-linear-pattern-extent.md) | 307.8 | 242.3 | 894 | -50.5 | 0.83 |
| [S177 — shared operation result contracts](step0177-shared-operation-result-contracts.md) | 316.6 | 247.8 | 894 | +8.8 | 1.03 |
| [S178 — shared occurrence placement](step0178-shared-occurrence-placement.md) | 309.4 | 244.5 | 894 | -7.2 | 0.99 |
| [S179 — shared pattern quantities](step0179-shared-pattern-quantities.md) | 379.1 | 301.7 | 910 | +69.7 | 1.19 |
| [S180 — shared move datum applied feature rules](step0180-shared-move-datum-applied-feature-rules.md) | 427.0 | 342.6 | 910 | +47.9 | 1.14 |
| [S181 — linear distance modes](step0181-linear-distance-modes.md) | 412.5 | 329.9 | 927 | -14.5 | 0.99 |
| [S182 — rectangular distance modes](step0182-rectangular-distance-modes.md) | 310.6 | 243.9 | 937 | -101.9 | 0.76 |
| [S183 — independent extrusion extents](step0183-independent-extrusion-extents.md) | 313.6 | 245.0 | 955 | +3.0 | 0.98 |
| [S184 — blind hole drill points](step0184-blind-hole-drill-points.md) | 368.9 | 292.4 | 964 | +55.3 | 1.18 |
| [S185 — semantic revolved edges](step0185-semantic-revolved-edges.md) | 360.8 | 280.6 | 971 | -8.1 | 1.03 |

## Ordinary architecture integrations

- [Change 0455 — Shape, Sketch and model construction](change0455-model-construction.md): accepted without advancing or replacing S185.

## Infrastructure reviews

These reports distinguish actual workload reduction, prevented redundant
execution, evidence reuse and organizational test migration. Their
original acceptance and follow-up records are retained.

- [I4 — qualification evidence reuse](infra0004-qualification-evidence-reuse.md)
- [I6 — qualification order](infra0006-qualification-order.md)
- [I7 — model selection](infra0007-model-selection.md)
- [I8 — native ray batching](infra0008-native-ray-batching.md)
- [I9 — reviewed test ownership and advisory delta](infra0009-reviewed-test-ownership-and-advisory-delta.md)
- [I10 — component authoring test ownership](infra0010-component-authoring-test-ownership.md)
- [I11–I13 — combined test ownership](infra0011-0013-combined-test-ownership.md)
- [I15 — presentation loft revolve test ownership](infra0015-presentation-loft-revolve-test-ownership.md)
- [I16 — body copy parameter edit test ownership](infra0016-body-copy-parameter-edit-test-ownership.md)
- [I17 — early pr branch validation](infra0017-early-pr-branch-validation.md)
- [I18–I19 — classification workspace proof](infra0018-0019-classification-workspace-proof.md)

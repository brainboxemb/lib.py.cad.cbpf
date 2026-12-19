# Step0126 — Parametric dimensional compensation and reusable component properties

Accepted on DEV 2026-12-08. [Issue #638](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/638),
[PR #674](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/674), [Change 0318](../../changes/0318-parametric-compensation.md).
I001 infrastructure acceptance [Change 0319](../../changes/0319-infra0001-integration.md)
is independent.

## Delivered contract

Four additional canonical API records: parameters.compensation,
parameters.grow, parameters.shrink and components.component-properties.
The existing component decorator contract documents factory with_properties
and with_compensation. Explicit signed scalar correction per side, one or
two sides, fixed/relative policies and optional finite bounds; preserve
native scalar dependencies. No implicit geometry offset, global slop,
new IR variant, native command or joiner library. Functional clearance
remains distinct from process correction and dimensional tolerance.
Policy fields are immutable literal values; explicit scalar correction may
be symbolic. Geometry validity remains with the geometry contract.

Opt in by declaring properties = ComponentProperties() on a decorated
class. The selected immutable profile binds after construction, before
build. Full replacement by with_properties; single-field replacement
by with_compensation, with_material and with_appearance. No implicit
child inheritance. Equal effective properties permit linked definition
reuse; unequal policies require independent definitions. Legacy ordinary
properties attributes remain supported, and conflicting opt-in declarations
or unconsumed nonidentity compensation fail explicitly. Material and
appearance retain their existing semantics. No extra native parameter.

Pin/socket and straight-flank dovetail are ordinary model examples and
qualification witnesses, not public joiner primitives. The optional
calibration coupon was omitted because the other witnesses cover the
agreed API; no physical printing/calibration is claimed. Native tests
verify the bounded correction through saved edits, profile width and
presentation, 0.30 mm radial pin/socket gap, normal dovetail gaps
0.2/0/0.4/0.2 mm, and rejection of an invalid zero-width edit with
measurement/save invalidation.

## Compatibility and architecture

Pinned production SCPF revision 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
in brainboxemb/lib.py.solidcraft.forge: root exports and component source
reviewed, no matching compensation/profile API found in those files or
dedicated compensation paths. This is additive CBPF authoring functionality,
not restoration of a claimed production API. Existing parity inventory
and limitations remain in [S124/S125 review](../../../notes/research/production-parity-inventory-s124.md).
No production repository changed.

Generated API symbols 133 to 137; all four additions and no removals.
Existing symbol contracts unchanged apart from source-location metadata.
Modeling operations 165 to 169, no removal; existing decorator description
extended and implementation location metadata updated. All 234 previous
API example outputs and 189 previous example IR outputs retained byte
identical. Existing source and native tests preserved; ordinary I001
tooling regression changes are independently approved. Reuse shared
scalar function builder in frontend.parameters to avoid public facade
import cycle. Existing native backend and runtime image unchanged.
No compatibility aliases for unreleased c_grow/c_shrink spellings.

## Exact acceptance and I001 coordination

- Original full premerge head df618be981ff137d2221d1a21639a5dcdec580ea,
  tested merge 92a3bd8665a50706ddd594cfe9a3dcd2e155cd20 on S125 20b29090.
- I001 #676 integrated at f7f2d739d4bb577f25cc567fbd00260f57a65513;
  permanent 48057666313 passed without creating a new step archive.
- Reconciled S126 head 6bc3ed014ace7a1c98a088a0b6ca4002b8e137b8,
  tested merge 566a715fe23835cf8a863c9b7d7e43a6d0988c3e.
  Tree comparison: only build.yml and step.txt overlap; retain all I001
  blobs except intentional branch-owned S126 build request. No active
  step.txt restored. ci.yml changes active_step from step0125 to step0126.
  All previously qualified S126 product/test blobs unchanged.
- Accepted DEV source 3526f7fe28f67d9fa136fbcf1f82a02697f574f8.
- Permanent evidence 12b2bd50b724336ae029da63ed00205a8e76eb6c.
- Immutable snapshot/step0126 e600639998b8e515a7698d6ef6d576e418d7e987.
  Qualified, accepted and archive trees are 77fb764317fc3580931dffbdcb4a30df14c862ca.
  Archive parents are S125 f18d896355a49acb9556352def06b4152e4f0c00
  and accepted S126 source; archive message binds exact evidence.
  S125 tag and accepted evidence source remain unchanged.

| Gate | Run | Result |
| --- | --- | --- |
| Original full draft | [48051215455](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48051215455) | 222.78 s; backend 148.86 s; all five layers and eight owner modules passed |
| I001 ordinary permanent integration | [48057666313](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48057666313) | Passed, archive skipped as intended |
| Exact ready on I001 | [48061379248](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48061379248) | 229.68 s; backend 152.50 s; all five layers passed |
| Governed merge | [48062415593](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48062415593) | Merge and dispatch passed |
| Permanent S126 | [48062505850](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48062505850) | 224.78 s; backend 149.64 s; primary and archive passed |

Downloaded original draft artifact 16164145433, ready 16168552212 and
permanent 16168244916. All three have identical 1,635 unit, 159 integration
and 530 native case identities and pass outcomes; no removed case in
these layers. 324 TEST IDs / 749 linked cases unchanged across the three;
all 315 unique linked artifact hashes independently validated in each
reconciled bundle. 238 API output files and 193 example IR files
byte-identical across the three; generated api/modeling/specification
JSON identical; runtime unchanged. Six static, one docs and one active
API checks passed. Ready/permanent tooling 309 passed, two skips
(previous 308 passed, two skips; three old frozen-maintenance
parameterizations superseded by four I001 cases).
Primary native scope only; no new Extended or actual consumer acceptance
claimed here. Pages/agent publication independent of software acceptance.

## Iteration account

Development started after approval 10:48 UTC. Scope amendment 11:05,
explicit lifecycle approval 11:10, merge hold 11:15. Full draft
qualified before hold release; earlier development failures included
lint/format, import direction, collection registration, guide inventory,
and parser typing. Reused the existing scalar expression builder and
corrected source/test registration without weakening acceptance criteria.
Previous draft qualification evidence preserved. No new framework.

Completion authorization 12:34 UTC. Reconciled exact source to I001;
ready transition 12:36:26, qualification run opened 12:36:29; original
concurrent draft canceled by readiness, not a software failure.
Evidence comparison, exact guard, merge command 12:42:28, permanent
run started 12:43:03. Primary evidence and immutable archive verified
shortly after 12:48 UTC. Approx. 14–15 elapsed minutes from final
authorization to archive verification, not measured continuous labor;
earlier elapsed work and hold are separate. During CI inspected exact
tree overlaps, actual evidence, production comparison and prior contracts.
Necessary dependency waiting and repeated status polling occurred before
the two qualification results; no dependent S127 code started. Initial
production repository lookup used the wrong .OLD alias and was corrected.
No speedup claimed; runner timing varies. Avoidable early feedback
cycles should be reduced by formatting and source checks before native
qualification.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S125](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0125/manifest.json) | [S126](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0126/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 159.2 | 224.8 |
| CAD phase (s) | 106.1 | 149.6 |
| CAD cases | 525 | 530 |
| CAD workers | 4 | 4 |
| CLI launches | 821 | 830 |
| Tooling (s) | 16.6 | 25.8 |
| Unit (s) | 6.8 | 10.6 |
| Source integration (s) | 1.9 | 2.9 |

Qualification was 65.6 s longer; CAD was 43.6 s longer. The CAD inventory changes by 5 cases and 9 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (26.9 s) and `test_native_composed_seat_on_orthogonal_arms` (26.7 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 525 common cases: 399.9 → 564.8 summed case-seconds; 5 added identities (4.5 s), 0 removed (0.0 s). Median matched-case time ratio 1.36 across 523 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_compensation_native` (5 cases, 4.5 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0125/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0126/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Remaining scope

MAIN remains S125; no promotion or consumer repin requested. S126
archive and evidence immutable. The existing independent CI/performance
work is not absorbed into S126. Automatic pattern suppression #626 and
general construction planes #297 are possible later design proposals,
not approved steps. Preserve component-property limits and do not infer
physical print fit or general geometry offsets from qualified examples.

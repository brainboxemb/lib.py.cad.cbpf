# Change 0431 — Material result architecture (S162)

Refs #947, #948, #1028, #1027. Maintainer approval 2026-12-14 12:53 UTC:
resume numbered milestones within the architecture program. Combine the
already integrated P3a and P3b work into one checkpoint. Do not reconstruct
historical intermediate milestones or rewrite any archive. Change 0430
and draft #1024 remain parked without an assigned step number.

## Objective and scope

Record the current DEV material result architecture as S162. Category:
internal execution correctness and a bounded extension to existing public
pattern composition. The source baseline is
`ec81f71fc94a7998fdce9af3d3a139b9982b929e`, after #1028 and #1027.
This checkpoint introduces no further production source changes.

P3a assigns current material handles to their producing result index in
the existing shared BodyExecution ledger. Consumption transfers ownership;
historical feature references remain separate. A stale or partly consumed
result cannot be reused as a current complete result. Empty material and
no material result are distinct. A final root must own its entire current
inventory.

P3b supports the complete original and generated body set of an ordinary
rectangular pattern as the ordinary operand of a circular pattern:

```python
from cbpf import Box, Parameter

nx = Parameter("nx_count", 1)
copies = Parameter("outer_count", 3)
sweep = Parameter("sweep_deg", 180)
seed = Box(6, 6, 6, name="Seed").move(x=60, y=5, z=3)
grid = seed.rectangular_pattern(count=(nx, 2), spacing=(14, 16))
model = grid.circular_pattern(count=copies, angle=sweep)
```

The root-owned, unannotated producer retains its original and generated
members through saved source and outer count, pitch, size and signed
angle edits. Use positive Z, start alignment, no reversal or omission,
exclusive source use and an ordinary repeat without a feature selector.
Bind the observed producer only during SolidCraft translation/execution;
the frontend, IR and public signatures remain unchanged. The existing
applied-feature patterns remain distinct. Do not infer a scalar body or a
persistent logical member from current cardinality or generated names.

## Compatibility and deferred work

Pinned production SCPF `0baee90cba948910821673293c2c58b8c58673f5` is the
comparison baseline already recorded in the P3a design. No production
change, new public signature or consumer migration. The existing public
ordinary pattern syntax is preserved; the nested complete-set combination
is a CBPF extension whose production parity is not established by the
prior P3 review. Existing ordinary independent and applied patterns,
Boolean operators and scalar operands retain their verified behavior.
No independent SCPF execution is claimed for this checkpoint.

Arbitrary set transforms, persistent member selection (#1030), dynamic
material participation (#1032), component-local complete-set repetition
and occurrence-set operations remain deferred. The P3c joint cut is
excluded from S162. No new runtime or test framework.

## Evidence and ordered acceptance

1. Preserve S161 tag `4c3f37f4075fdd241a2285955d31d63e252ea568` and
   the already-integrated source ancestry. P3a #1028 permanent primary
   49248759089 and Extended 49249105696 passed. P3b #1027 Ready
   49252473195 and permanent primary 49253899688, Extended 49254240575
   passed; 1904 unit, 479 source integration, 539 tooling, seven
   architecture and 750 measured SolidCraft cases were recorded at
   the P3b Ready checkpoint. These are historical integration evidence,
   not the acceptance run for the newly numbered S162 tree.
2. Update the development plan, design summary and CHANGELOG; move
   `ci.yml` to step0162 with unchanged runtime and complete layers.
   Preserve existing executable specifications, tests and API records.
3. Full Ready acceptance on the exact new candidate and current DEV
   base: all existing source and geometry assertions, API documentation
   and measured replay must pass. Check no production or test source
   changes relative to the integrated baseline and review affected
   module checks. Do not bypass historical snapshot integrity.
4. Owner-authorized /merge via the existing policy; verify permanent
   primary publication and exact immutable snapshot/step0162. Record
   actual evidence and the completion review only after those checks.
5. Start S163 P3c only after S162 archive; #1031 remains its prepared
   candidate, not an accepted milestone. P3d direct-engine research
   may proceed independently; no P3d product implementation yet.

See the original [P3a record](../../notes/research/p3-result-lifetime-contract.md)
and [P3b record](../../notes/research/p3-complete-set-contract.md) for
design history and measured counterexamples.

Status: proposed numbered checkpoint of integrated source; full Ready,
owner integration, permanent evidence and exact archive pending.

## Accepted result

Full Ready 49292045898 passed in 352.1 s at `20a34b11`; owner merge
#1035 integrated the exact tree on DEV at
`43966f1ffb4712064ae368359dcaafc52b9f5fa7`. Permanent primary
49293564272 passed in 320.1 s with 1904 unit, 479 source integration,
539 tooling, seven architecture and 750 measured SolidCraft cases.
Published evidence `4c485befe2f27f3e44e6f9f97fa6c0e1b3169991`.
The immutable `snapshot/step0162` at
`024337266d0959adf2b191302dfd76fc8247b95e` has the exact tested and
accepted tree `d506fe15c5cf2bb734c6825b8ff54f106d4d7bc5`.
Independent Extended 49294879631 was running at this checkpoint.
See the [S162 review](../history/reviews/step0162-material-result-architecture.md).

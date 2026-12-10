# Change 0311 — Optional native evidence saves (#622)

Status: approved direction, candidate only. Base DEV
`ee8d9ee91982eb3acf4ad39b28ce32d75864ad40`. No new modeling step.
Maintainer clarification 2026-12-08: the infrastructure serves development
and AI-readable evidence. Native model downloads are optional unless
required by the verification or export contract. This change is separate
from the persistent-session diagnostic #663.

## Design impact

Keep test identities, independent geometry, measurements, command translation
and observed wire responses, API/IR, source/runtime identity and all required
save/reopen/export witnesses. Do not retain native files merely to publish them.
Pages already checks actual artifact presence; modeling_api.py emits IR,
execution, verification and stub evidence, not mandatory .sc paths.

First bounded candidate:
- `tests/native_legacy/test_solidcraft.py`: the shared shape/mirror example
  helper explicitly saves and asserts a nonempty file for every case.
  Retain a representative end-to-end explicit save witness (single_box);
  other cases keep all geometry, identity, exact translation, trace pairing,
  and PNG checks. Assert no native file or save request for those cases.
  The mirror verification VER-SC-BMIRROR-NATIVE-EXAMPLES requires independent
  bounds/volume/identity/features/command trace, not saved output. Other
  persistence and export tests remain untouched.
- Remove only terminal edited.sc saves in adapter shell (two parameterized
  cases) and parameter edits (three cases). Both initial model.sc saves,
  independent reopen processes, every edit and independent measurement
  remain. No later use of the terminal file; no reduction of persistence
  criteria in VER-SC-SHELL-NATIVE-WALL-EDIT or VER-PARAM-SET-SC-NATIVE.
  Keep the failed-save contract unchanged.

## Ordered work and acceptance

1. Confirm exact source diff and expected save reduction by parameterized
   inventory, preserving all existing node IDs and verification mappings.
2. Run focused source/native feedback using existing qualification workflow.
   Inspect actual traces and representative save artifact, retained
   verification outputs and absence of removed optional native files.
3. Before acceptance, restore inherited build request, run exact full primary
   and compare JUnit nodes/outcomes, TEST links and independent assertions.
   Validate current Pages/evidence links and confirm no required file consumed
   later is missing. Measure actual saves and same-runner wall time;
   no performance claim from across-run variance.
4. Integration follows #374/#622 governance at an appropriate compatible
   modeling boundary; never rewrite or republish accepted snapshots.

No new framework, artifact policy switch, new public API or permanent
workflow. Broader no-reopen inventory is a subsequent source-led review.

## Full candidate evidence

Draft #664, head `77ed5e26d1c183540b5485279e4521b7febc3b3a`,
tested merge `5b548a454c09b0abbd3b1fa9e9b6473082844ac5`,
[run 48025613549](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48025613549),
artifact 16151724654. Full primary fail-fast passed; 156.3 s runner,
97.0 s native, four workers and 821 real CLI sessions.

Independent ZIP comparison with accepted S124 artifact 16144579513:

- Exact JUnit product node IDs and outcomes: 1599 unit, 149 integration,
  525 native, 6 static, 1 active API and 1 docs unchanged. Tooling 304 to
  310 is the already accepted #653 policy correction; shared outcomes match.
- Exact 305 TEST IDs, 700 VER/case/status/native/trace-path mappings, runtime
  digest and all 165 modeling operations' support and evidence links unchanged.
  Every modeling evidence path resolves inside both artifacts.
- Native wire request inventory 9141 to 9088. Exactly 53 save calls removed
  (583 to 530 canonical saves); **all other command counts identical**.
  All 274 observed canonical doc.open requests and 273 distinct paths
  unchanged. 48 shared example copies and five terminal edited copies removed.
- Exactly 53 fewer .sc files (635 to 582), 2,264,838 uncompressed bytes
  removed. single_box, initial shell and parameter-edit model.sc files
  retained; no reopened file missing. New current downloads absent by design.
- Cross-host S124 permanent 150.4 s native vs candidate 97.0 s is NOT a causal
  performance comparison. No 120-second full qualification claim. Need
  same-host comparison or direct per-call timings to quantify the savings.
- Pages current generator is conditional on actual retained artifacts; full
  docs gate passed. No current site publication/link-audit execution yet.

Restore inherited build.yml before integration. Keep candidate unmerged
until the compatible step boundary; do not rewrite S124 archive.

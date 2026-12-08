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

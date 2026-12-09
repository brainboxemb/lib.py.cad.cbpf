# Change 0355 — Declarative qualification and Extended workflow

Issue #773; parent #374. Baseline DEV 515244b0.

## Scope

Continue the module ownership correction of Change 0354. The qualification
action and Extended workflow still contain six multiline run programs.
Keep meaningful YAML comments, named steps, inputs, artifact contracts,
read-only permissions and existing qualification selection.

The qualification action is local to the same checkout as its two
callers in ci.yml. Both current callers use the modern module layout.
Older immutable revisions retain their original actions. Use the existing
source dependency setup command directly and move GitHub argument
translation into the build owner. The runner remains the single owner
of selection and strategy validation.

Extended must retain exact accepted source/evidence checkout identity
and the six sparse evidence paths. Validate immutable inputs before
checking out the accepted revision. Keep current workflow code separate
from the exact accepted source, with read-only credentials. Check primary
applicability through the shared evidence reader; compare runtime identity
even after a failed execution. Execute the accepted source's own runner
and source setup where available, with its original installed-tooling
route for older layouts.

## Ordered acceptance

1. Extract the qualification action scripts, test all argument modes and
   invalid selections; prove ordinary draft and full acceptance.
2. Extract Extended checks and bootstrap, test current, snapshot and
   adopted evidence and mismatched identities/runtime; preserve failure
   propagation and artifacts.
3. Verify both actual integrated workflows and measure Extended checkout
   and setup. Do not advance the modeling milestone or change snapshots.
   No new workflow, dependency manager, cache or framework.

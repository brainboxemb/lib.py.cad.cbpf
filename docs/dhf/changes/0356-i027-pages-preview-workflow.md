# Change 0356 — Declarative read-only Pages rendering

Issue #776; parent #374. Baseline DEV 515244b0. Independent of I026.

## Design

Keep the existing read-only PR checks, current-only scope, exact candidate
evidence validation, Hugo renders, family compatibility, chapter/link/agent
proof, lane-local homepage proof, Chromium and artifact names. Move the
implementation from nine multiline workflow programs into the existing
Pages owner. Call the existing render and audit operations; do not copy
their algorithms or introduce another workflow framework.

The only current render-pages caller already needs Python and Pages
tooling to prepare its checkout. Install its five declared owner dependency
closures directly from source once before that preparation. The composite
then configures Go/Hugo and renders. Use the same source setup in the
current-template job. Historical revisions retain their original action.
Independent installed module tests and write-authorized publication jobs
remain unchanged. Browser installation and execution are separate named
single commands. Useful YAML comments are allowed.

## Ordered acceptance

1. Extract the read-only preview operations and remove repeated local
   package builds/setup. Test source fallback, exact evidence flags,
   rendering scope, required markers and lane projections.
2. Run actual Pages draft rendering, chapter/link and Chromium checks.
   Ready must include actual three-lane rendering and homepage proof.
3. Review exact job inputs/outputs and measure actual setup times.
   Integrate only after the current I026 qualification boundary; preserve
   full required primary acceptance. No modeling step advance.
4. Address trusted publication, history, maintenance and merge-policy in
   separate reviewed work; do not weaken their trust boundaries.

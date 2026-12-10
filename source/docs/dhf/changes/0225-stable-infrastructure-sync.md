# Change 0225 — Stable infrastructure synchronization

Maintainer-approved CBPF promotion and simplified publication (#526, #531).
The stable promotion retains the accepted S107 product tree and adds an
owner-only stable qualification request in the existing build-request workflow.
Synchronizing main back into dev must preserve the immutable S107 snapshot and
its original build/dev evidence.

The frozen maintenance guard recognizes the existing infrastructure paths, but
not .github/workflows/build-request.yml. Admit this exact workflow path as
maintenance; do not broaden the allowance to arbitrary workflows, modeling
inputs, source, tests, or runtime contracts. The workflow dispatches the same
qualification and does not change the qualified modeling contract.

Regression: extend the real-Git frozen maintenance test to include this exact
workflow, retain the evidence and snapshot identities, and preserve the
existing rejection of product changes. Qualify the current PR head, merge
through repository policy, and verify read-only permanent maintenance.
After stable main acceptance, synchronize the permanent lanes through the
normal direct main-to-dev PR. No new modeling step, no republishing frozen
evidence, no new release, and no Drawing changes.

# Change 0217 — Native probe failure diagnostics

Approved developer-tooling continuation under #374, following #514.
No modeling/API change, new test obligation for product, accepted evidence
rewrite or new required gate. Existing Model Probe was proven on a native
success and a source-only invalid dimension. Prove what a developer sees
when valid neutral intent cannot be realized by the real CAD backend.

## Pilot and acceptance

- Use the existing independently specified impossible Shell geometry
  (80 x 50 x 30 mm, inward wall 40 mm) through a trusted disposable
  frontend model fixture. The existing native test and
  VER-SC-SHELL-IMPOSSIBLE define rejection; this pilot evaluates tooling,
  not a replacement for the product test.
- Run the existing native probe with a fresh output directory and require
  nonzero exit; retain source, IR, real runtime identity and launch,
  structured diagnostic, trace, compact index and artifact hashes.
  No successful execution/measurement claim.
- Inspect actual failed response. If the index misses observed failure
  information, improve only the projection, preserving the raw trace and
  distinguishing transport/tool status from geometric verification.
- Keep the existing successful Box and native-case pilots. No product
  assertions changed. Extend the advisory native tool pilot; use exact
  primary qualification and repository merge policy.
- Report actual findings and limitations. No independent agent benchmark
  is implied by a scripted failure reproduction.

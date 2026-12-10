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

## Observed native failure

Actual native run 47575301987, artifact 15956376036, exact merge revision
7e33bb865132cd899addaca2f56aac7b4db6e72b. Both successful native Box and
impossible Shell pilot assertions passed. The Shell probe loaded neutral
intent, launched one real SolidCraft session and returned code 1 after
1.072 s on an already available image. It did not emit successful
execution or measurement. Diagnostic: BACKEND_COMMAND_FAILED, operation
solid.shell, request ID 4. SolidCraft reported that the 40 mm wall leaves
no room inside the body. Raw reply isError=true. The compact wire index
correctly reports tool_error and the same error text; no projection
implementation change is needed.

Downloaded evidence independently checked: 12/12 artifact digests;
three observed tool calls (box, model.faces, shell), 9,031-byte raw trace
and 1,816-byte index. Added exact diagnostic/request/reply identity
assertions based on the observed protocol. Rerun on the final compatible
candidate; no product tests weakened or added.

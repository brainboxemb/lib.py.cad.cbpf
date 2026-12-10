# Change 0395 — Agent discovery costs and portable reading workflow (I057)

Issue: #894, follow-up to #891 and #374. Documentation only.

## Scope

Explain the existing output-first route in the developer guide, compare
direct build-output reads with the existing documentation projection,
and state the limits of the measured evidence. Keep the website the
primary human reading surface. No new service, format, registry, workflow
or publication behavior. PR #846 owns the overlapping AGENTS.md and
documentation architecture changes; coordinate rather than edit them.

## Existing evidence and decision

The [D1–D5 pilot](../../notes/research/documentation-context-pilot.md)
measured extraction time, serialized byte sizes, file reads and scripted
development tasks; it explicitly did not benchmark independent agents
or tokenizers. [Change 0226](0226-documentation-lane-projection.md)
measured the earlier documentation projection at 169,893,799 logical
file bytes versus 3,961,484,802 for the complete build tree (95.71%
smaller); this was a Pages input comparison, not model input or network
transfer. The current projection and history layout have since changed.

Current readback, 2026-12-10, without a local repository checkout:

- build/dev commit 5b0dfa12180d21a1d7b40c9ae360e5ca183852de
- doc/dev commit 4436e6ba1b0ccfae80abdfb7c5786be820107f04
- Both agent/ trees have identical Git tree SHA
  a3cbc2cfd5122afe308c70f5f21ca38c9d7e575f.
- agent/: 1,070 files, 10,519,962 logical bytes; full doc/dev:
  1,708 files, 22,399,253 logical bytes.
- The recursive build/dev listing is truncated; do not report its
  partial byte sum as the complete current tree size.

| Actual file | UTF-8 bytes |
| --- | ---: |
| doc/dev manifest.json | 496 |
| agent/index.json | 2011 |
| agent/api/primitives3d/box.json | 10333 |
| agent/evidence/tests/test-box-api-dimensions.json | 9625 |
| Total for these four reads | 22465 |

The known Box feature and projection manifest alone total 10,829 bytes.
The three agent files are identical in both branches. Fetching one
known file from build/dev or doc/dev has no intrinsic model-context
saving from the copy. The documentation projection groups current
reader inputs and carries the source/build binding, avoiding bulk
retrieval of unrelated build history. The agent records are already
part of build output; do not invent a separate generation path.
Git tree identity also means identical blobs are reused, not that
publication work or network costs are zero.

The published manifest describes source 77837d00; current DEV at
04f2ae41 has advanced by a Markdown-only change. The manifest's
stale flag describes its captured inputs, not every subsequent source
tip. The reader must check live source identity before modifying code.
Observed test results remain bound to their actual qualified source
and adoption receipt.

## Portability and acceptance

Review the published guidance for ChatGPT with repository file access,
Codex, Claude Code, GitHub Copilot and Cursor. Read-only lookup uses
ordinary Markdown/JSON and exact Git references, not a model-specific
service. For any agent that does not automatically load AGENTS.md,
explicitly direct it to read the canonical file; do not duplicate
engineering policy in vendor-specific instruction files.

For a controlled later comparison, use the same pinned revision,
permissions and task for each agent: find the Box dimension tests,
identify the measured geometry proof and report an unmapped Slot API
without inventing a link. Compare direct build files, doc projection
files and source search. Record requested bytes, tool calls, input/output
tokens where available, elapsed time, cost or unavailable, and exact
answer correctness. Include warm/cold retrieval and any compulsory
checkout separately. No independent multi-agent run or currency saving
has yet been demonstrated. Do not claim universal support or an agent
performance advantage from file sizes alone.

Update the existing developer guide, verify introduced links, check the
Markdown-only classification and integrate through the owner policy.
No change to the accepted CAD evidence or software qualification.

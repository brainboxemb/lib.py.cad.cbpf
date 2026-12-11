# Change 0402 — Restore DEV publication after stable promotion

Issue #933. Baseline DEV and MAIN `8d0165964345185735d80102f9eea09f9621813c`, S0137. Infrastructure correction; no new modeling step or public CAD behavior.

## Observed failure

DEV qualification 48753107350 published evidence for 5c0bf9d1. MAIN promotion #929 fast-forwarded DEV while the agent publisher was running; the exact-source guard rejected publication. MAIN qualification ran but DEV was not dispatched. The explicit recovery command /build dev qualification was rejected by the trusted parser (48757765760).

## Approved correction

Preserve the source/target lease checks and existing ownership. Accept the exact owner DEV qualification command through the same parser and actions-only dispatch. When the merged PR is a DEV-to-MAIN software promotion, explicitly dispatch MAIN and synchronized DEV qualification; verify the DEV ref equals the accepted commit before dispatch. Ordinary DEV integration, optional adoption, Markdown-only classification and archive rules remain unchanged. No new workflow, runner, registry or verification presentation. No direct writes to evidence branches.

The synchronized promotion commit has the old MAIN step in its first parent and the already accepted DEV step in its second parent. On DEV, if the active step differs from the first parent but equals the second parent of a two-parent merge, require the existing immutable snapshot and publish only current evidence. Bind the exact snapshot through publication, retain all existing frozen evidence checks and reject a missing or changed snapshot. MAIN promotion and single-parent DEV acceptance retain their existing rules.

## Ordered acceptance

1. Test exact command grammar, malformed requests, owner authorization and promotion identification. Test dual dispatch, a moved DEV ref, Markdown-only changes and ordinary DEV adoption/fallback using existing governance tests.
2. Exercise a real shallow Git checkout of a synchronized promotion with an already archived new milestone, and reject the missing or changed snapshot. Verify the historical tree/tag and current source separately. Qualify the current PR head/base and review independent module checks. Activate trusted workflow only through reviewed MAIN promotion; coordinate S138 (#930/#931).
3. Run the existing owner DEV qualification on the actual current revision if needed. Verify the primary manifest, agent baseline and projection manifest, then published DEV Box/test records agree on the source identity. Retain the immutable snapshot and Stable release. Check future promotion dispatch in live CI; do not infer acceptance from unit tests alone.

# Change 0204 — Promote the pinned native Hugo Pages renderer

Refs #374, #479, accepted #488 and #495. Main remains the trusted
publication entry point. Promote the exact squash revision
`d5828facab4edc646ab6ec7f586f25e5661849a8` of the DEV renderer,
not the mutable dev branch, without promoting the product or its milestone.

## Design

- Keep the renderer checkout and dependencies in a read-only job without
  persisted checkout credentials. Fetch exact source/evidence inputs with
  the accepted shallow bootstrap and render both Hugo roots; do not run CAD.
- Capture the five input branch identities after bootstrap, before rendering.
  Upload only generated static output, and pass input identities to the
  publication job as data. Main PR runs exercise the same renderer but
  never publish.
- Separate privileged publication onto a fresh runner using only the
  trusted main checkout and its existing atomic publisher. Download the
  generated site as data; never execute code from the artifact or the DEV
  checkout in this job. Reject invalid or moved input identities, including
  previously absent branches, before publishing. Retain the existing
  freshness check immediately before push and the hosting refresh request.
- Pinning a later renderer requires a separately reviewed change. Do not
  add a mutable ref input or change merge policy, qualification, product,
  snapshot tags, or accepted evidence. Existing source/evidence lanes and
  historical redirects remain supported.

## Acceptance

1. Existing main primary qualification, isolated publisher regression
   tests (including explicit render identities and moved refs), and
   actual complete read-only Hugo render at the pinned revision.
2. Check chapter audit, expected root routes, and existing compatibility
   and history behavior. PR preview must not write or publish.
3. After the DEV permanent qualification for #495 and exact main PR
   checks pass, use the normal owner-authorized squash policy. Observe
   publication and verify live DEV chapters, search and historical routes.
4. Any remaining direct DEV publication entry point must be removed in a
   separate coordinated DEV change; only the trusted main renderer should
   publish. No publication from an unreviewed mutable DEV checkout.

The current proposal deliberately does not claim that permanent publication
or live website verification has already happened.

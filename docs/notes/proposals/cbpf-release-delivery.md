# CBPF v0.1.0 release delivery

Maintainer requested the first package release before EXP work on 2026-12-11.
Release issue #526; MIT decision #359. This preparation does not create a tag,
claim a release, or advance the active CAD milestone.

The library template's proven publisher at
`brainboxemb/template.cad.library@e701bf0a9cba61fb7f29e6d996478bb908446f21`
is reused in the existing CI owner, including its annotated-tag, exact-main
and conflicting-tag checks and publisher tests. CBPF does not use the template's
build-plan layout or cadlib package root. The release preparation uses CBPF's
exact current Stable primary manifest from build/main, verifies the complete
five-layer qualification, and does not fall back from an invalid current manifest.

The read-only preparation builds wheel and sdist, checks their MIT metadata,
license bytes and product Python source against the exact checkout, and installs
each in a fresh Python 3.12 environment. The existing Box CLI expectation is
used for the installed package check. The release job is separate, restricted to
an owner issue comment, and verifies the retained artifact digests. No PR can
publish. The publisher checks the live main head, retains existing tags, and
attaches the verified distributions and checksums without replacing an existing
asset. If an asset upload fails, retain the original artifact and rerun the
failed publication job; never overwrite a release tag or asset.

The command is `/release v0.1.0 <exact-main-sha>` on issue #526 once reviewed
promotion and permanent main qualification have passed. The changelog date
must match the actual UTC publication date. Extended qualification is checked
separately before dispatch. No PyPI publication, new CAD step, snapshot rewrite,
EXP change, or source changes to production Forge. The status of previously
frozen copies remains a separate license decision.

Acceptance: release PR preflight and all existing required qualifications
pass; permanent DEV and MAIN evidence is verified; the exact annotated tag,
GitHub release and asset digests are confirmed. If an external delivery action
fails, do not claim that the release is complete.

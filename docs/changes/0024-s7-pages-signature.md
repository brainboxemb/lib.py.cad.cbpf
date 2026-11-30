# Change 0024 — Display the approved S7 signature

Status: implementation support for approved change 0023.

The trusted main Pages renderer must accept the keyword-only marker
(*) in the S7 cheatsheet signature, just as the S7 producer does.
Keep the existing safe syntax allowlist; add only the literal asterisk.
No new execution path, public operation or source promotion.
Test Cylinder(*, d, h, axis=Axis.Z) as candidate data. Record the
maintainer-requested production compatibility comparison rule in AGENTS.md.

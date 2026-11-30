# Forge DEV plan

This canonical plan on main contains only unfinished work.

## Current work

### Architecture baseline (issue #1)
Review requirements, architecture, design impact, documentation and testing approach. Obtain explicit acceptance before implementation. During initial bootstrap this PR targets main so the stable plan is authoritative; synchronize accepted baseline to dev.

### Step0000 / step0001
Create a separate change proposal for repository/tooling bootstrap and the one-box frontend-only implementation. Review it before implementing. Inspect template.cad.library for the minimal reusable CI path; configure Python coding standards, isolated tests, generated API inventory/reference/concept overview and IR evidence. Prove the example runs without any backend. Review all source and evidence before S2.

### Step0002
Add one real backend interaction without changing the user example unnecessarily. Define the execution contract, separate runtime setup, trace and geometry verification. Review before S3.

### Step0003
Propose explicit representation of two independent boxes. Prove frontend-only operation without backend runtime. Retain the prior step as an independent snapshot.

## Ordering

Baseline approval -> S0/S1 acceptance -> S2 acceptance -> S3 acceptance. Later phase order belongs to requirements.md until selected for implementation.

## Open decisions

S1: package names, IR and geometry conventions, tool selection and minimal shared CI adoption. S2: actual backend protocol and version/setup. Build override schema and publication mechanism must be proven rather than assumed.

# Step0003 design log — Backend substitution experiment

Retrospective record based on this snapshot's README and repository design decisions. Added during S6; no historical implementation change.

## Accepted decisions

Selectable StubBackend implements the existing Backend contract and records simulated execution, separately from real geometry evidence.

## Limitations at this step

The stub bypasses native translation and protocol processing; it is not a geometry engine. Only one BoxIR is supported.

## Follow-up / supersession

Superseded in S5 by connector substitution (change 0018, #36). This historical snapshot retains its original implementation.

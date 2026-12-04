# Step0001 design log — Backend-free modeling

Retrospective record based on this snapshot's README and repository design decisions. Added during S6; no historical implementation change.

## Accepted decisions

A trusted Python script returns a Shape directly; Forge loads it into ModelIR. Box is centered on all XYZ axes. The frontend and IR do not import execution layers.

## Limitations at this step

Only Box intent is available. Sphere and independent objects are unsupported; no actual geometry is evaluated.

## Follow-up / supersession

Native execution begins in S2. Independent objects and references require later proofs. See changes 0003, 0012 and 0014.

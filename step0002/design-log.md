# Step0002 design log — Native execution

Retrospective record based on this snapshot's README and repository design decisions. Added during S6; no historical implementation change.

## Accepted decisions

Explicit Forge backend configuration and lifecycle; typed BoxIR to BoxCommand translation. Measurement, save and screenshot are independent client requests.

## Limitations at this step

Only one BoxIR per execution is supported. No Boolean or transform execution, no second real adapter.

## Follow-up / supersession

Later operations extend this baseline; see [README](README.md) and REQ-015.

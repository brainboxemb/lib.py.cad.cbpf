# Change 0012 — Remove the public Model wrapper

Status: explicitly approved by maintainer 2026-11-30; issue #27.
The S3 snapshot introduced an unnecessary mandatory public Model wrapper.
The maintainer explicitly requests a correction to accepted S3 as well as
the still-unaccepted S4. This supersedes compatibility provisions in 0011.

## Public model contract

S3:

~~~python
from forge import Box

model = Box(60, 40, 10)
~~~

S4:

~~~python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
~~~

Forge.load_model accepts a Shape and returns ModelIR((shape.to_ir(),)).
Remove the frontend Model class and all exports, no compatibility shim.
Keep the existing ModelIR, backend and execution lifecycle unchanged.
Independent objects/assemblies remain separate later requirements.
S1/S2 are historical snapshots, not changed by this correction.

## Acceptance

Both S3 and S4 independently pass static, unit, integration and docs
checks; their API inventory contains no public Model. Verify the direct
shape loader, unsupported Model import, invalid script result, polymorphic
shape substitution, and real single-box native regression. S4 Join remains
unsupported on both backends. Preserve evidence and record the correction
in the architecture and design impact. Use existing PR #25 for one coherent
qualification, with build.yml selecting both affected steps in draft.

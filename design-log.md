# Step0097 — static assemblies first

Change [0195](docs/dhf/changes/0195-s97-static-assemblies.md), issue #412.
Accepted S96: 4b84ba1b, snapshot 224c361d. Production reference
538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Active decisions

- Joint-free component/assembly composition using +; named reusable
  subassembly boundaries, no material union or implicit joint.
- Preserve Shape.attach and all existing Shape Boolean behavior.
- Reuse ComponentIR, existing occurrence placement/copy and root parameter
  binding. No public Placement class, no separate solver.
- An unnamed sum selects siblings in the existing owner and retains the
  original authoring/action chronology; a named Assembly scope or @assembly
  is the explicit reusable native group. This is the initial bounded
  implementation decision for review, not a fully qualified contract.
- #470: copy exact local main policy and primary governance tests here,
  preserving immutable S96 evidence and existing dev archive machinery.

## Qualification state

First checkpoint candidate: named context, decorator, addition, root
parameter tests and IR examples. Cheap qualification pending. No claim
of native assembly qualification yet. Later checkpoints: native nested
and linked-copy pose evidence, associative align/on, minimal generic assembly saved edits, complete API/native verification. Mechanical joints deferred. Actual HUB75 qualification belongs to the consumer, not Forge.

Production uses an Assembly collection and explicit group names; DEV
reuses existing nested component owners for named groups. Production's
Placement constructor and attachment/joint solver behavior are not
restored by this step. Exact additional reference forms are deferred
until supported by native evidence.

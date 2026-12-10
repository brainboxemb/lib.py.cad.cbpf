# Changelog

Notable changes to CAD-Bridge Python Forge (CBPF) are recorded here.
Milestone numbers identify development snapshots, not Python package
release versions. A milestone accepted on DEV is not automatically
promoted to MAIN.

The current milestone is defined in [step.txt](step.txt). The
[development history](https://brainboxemb.github.io/lib.py.cad.cbpf/dev/history/)
provides the full chronological record, including older milestones,
individual changes and qualification evidence.

## Development milestones after the Step 0125 stable baseline

The following milestones and maintenance changes are accepted on DEV.
Stable promotion is separate.

### Step 0137 — Positioned sketch revolution

- Support a principal axis through the authored origin of a positioned
  or rotated sketch frame, while preserving explicit AxisLine semantics.
- Qualify orthogonal revolve cut and pattern examples and saved parameter
  edits. Editable rotations and attached support-face sketches remain
  outside the supported scope.
- [Snapshot](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0137)
  · [Change 0397](docs/dhf/changes/0397-s137-positioned-sketch-revolve.md).
  Catalog consumer acceptance is separate.

### Step 0136 — Applied operation identity

- Separate exact authored operation identity from use-specific eligibility,
  including modifier source selection in neutral model intent. This does
  not establish general backend feature-pattern or cut-edge support.
- [Snapshot](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0136)
  · [Change 0366](docs/dhf/changes/0366-s136-operation-reference-eligibility.md).

### Steps 0135 and 0134 — Research and design

- Record the operation-composition design and rounded-slot investigations,
  including mirror alternatives and grouped opening-edge feasibility.
- These are archived design/research records, not accepted software
  releases. They do not establish a public generated-cut-edge selector.
- [Design proposal](docs/notes/proposals/s135-operation-composition.md)
  · [Change 0348](docs/dhf/changes/0348-cut-contour-edge-lineage.md).

### Step 0133 — Signed principal axes

- Qualify signed principal-axis directions.
- [Review](docs/dhf/history/reviews/step0133-signed-principal-axis.md).

### Step 0132 — Direct test selection

- Retire the active model-group registry in favor of direct test
  selection; preserve full acceptance gates.
- [Review](docs/dhf/history/reviews/step0132-direct-test-selection.md).

### Step 0131 — Functional specifications

- Improve modeling fundamentals, Box and shape-composition specifications,
  independent verification criteria and website traceability.
- [Review](docs/dhf/history/reviews/step0131-functional-specifications.md).

### Step 0130 — Component configuration

- Qualify independent component suppression using direct creation
  features rather than the rejected pattern-based investigation.
- [Review](docs/dhf/history/reviews/step0130-component-configuration.md).

### Step 0129 — Assembly configurations

- Qualify assembly configuration examples with selectable component
  geometry. Independent component feature suppression follows in Step 0130.
- [Review](docs/dhf/history/reviews/step0129-assembly-configurations.md).

### Step 0128 — Construction planes

- Add general reusable construction planes with positioning and rotation,
  and qualify supported arbitrary-plane mirroring.
- [Review](docs/dhf/history/reviews/step0128-construction-planes.md).

### Step 0127 — Pattern suppression

- Qualify automatic exclusive pattern-cut suppression.
- [Review](docs/dhf/history/reviews/step0127-pattern-suppression.md).

### Step 0126 — Dimensional compensation

- Add parametric dimensional compensation and reusable component properties.
- [Review](docs/dhf/history/reviews/step0126-compensation.md).

### Development infrastructure and documentation

- Separate ordinary integration evidence from immutable milestone
  acceptance; keep the active milestone marker separate from qualification layers.
- Consolidate the root configuration and move engineering documents and
  test inputs to their functional owners.
- Clarify developer architecture, CI responsibilities and exact-revision
  evidence navigation. Retain the existing qualification and publication
  boundaries.
- [Change 0319](docs/dhf/changes/0319-infra0001-integration.md)
  · [Change 0396](docs/dhf/changes/0396-current-architecture.md).

## Step 0125 — Stable baseline

- Stabilization, public API readability and release readiness.
- Qualified on MAIN; earlier milestone history remains available through
  the existing archive.
- [Snapshot](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0125)
  · [Review](docs/dhf/history/reviews/step0125-stabilization.md).

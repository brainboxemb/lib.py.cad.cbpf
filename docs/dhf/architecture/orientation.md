# Architecture orientation

Read [fundamentals](fundamentals.md) first if the Forge modeling semantics
are unfamiliar. This is a navigation view, not a second architecture
contract. The [controlled architecture](README.md) and current
[design log](../../../design-log.md) are authoritative for constraints
and design decisions. Their historical sections describe earlier steps,
not necessarily the current implementation.

## Follow one model through the library

```text
Python model -> Frontend -> Neutral IR -> Forge execution -> Adapter -> CAD runtime
                                          ^                    |
                                          +--- observed result-+
```

| Responsibility | Entry / source | First feedback |
| --- | --- | --- |
| Public modeling intent | [frontend](../../../src/forge/frontend/) and [public API](../../../api/) | [frontend unit tests](../../../tests/unit/frontend/) |
| Typed geometry, expressions, parameters and authored dependencies | [IR](../../../src/forge/ir/) | [IR unit tests](../../../tests/unit/ir/) |
| Load, execute and coordinate the backend lifecycle | [Forge entry point](../../../src/forge/forge.py) | [engine unit tests](../../../tests/unit/engine/) |
| Neutral planning and native realization | [backend](../../../src/forge/backend/) | [backend unit tests](../../../tests/unit/backend/), then [native adapter tests](../../../tests/integration/backend/) |
| Complete user-to-CAD behavior | [model authoring guide](../../../model-authoring.md) and [examples](../../../examples/) | [Forge integration](../../../tests/integration/forge/) |
| Shared value types and diagnostics | [shared](../../../src/forge/shared/) | [shared unit tests](../../../tests/unit/shared/) |
| Development tooling and evidence | [infrastructure modules](../../../modules/README.md) | independently owned module tests, no CAD by default |

Frontend may construct IR; neither owns native execution state. The
engine owns lifecycle, the adapter owns native command translation and
observed runtime identities. Keep authored geometry separate from observed
topology. Do not leak backend handles into neutral intent. A simulated
result is not a native geometry observation.

For current placement, reference, parameter and operation ownership,
read the relevant current sections of the [controlled architecture](README.md)
and [design log](../../../design-log.md); do not infer behavior from an
early historical step. A material ownership or dependency change needs
approved design impact. See [test architecture](testing.md) for what each
layer may prove.

Next choose the [developer workflow](development.md). Look up a feature
or test in the generated reference only when needed; an internal refactor
or failure may start from an architecture owner or a test node instead.

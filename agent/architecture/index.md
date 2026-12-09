# Architecture orientation

Read [fundamentals](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/docs/dhf/architecture/fundamentals.md) first if the Forge modeling semantics
are unfamiliar. This is a navigation view, not a second architecture
contract. The [controlled architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/docs/dhf/architecture/README.md) and current
[design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/design-log.md) are authoritative for constraints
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
| Public modeling intent | [frontend](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/src/cbpf/frontend) and [public API](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/api) | [frontend unit tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/unit/frontend) |
| Typed geometry, expressions, parameters and authored dependencies | [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/src/cbpf/ir) | [IR unit tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/unit/ir) |
| Load, execute and coordinate the backend lifecycle | [Forge entry point](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/src/cbpf/forge.py) | [engine unit tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/unit/engine) |
| Neutral planning and native realization | [backend](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/src/cbpf/backend) | [backend unit tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/unit/backend), then [native adapter tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/integration/backend) |
| Complete user-to-CAD behavior | [model authoring guide](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/model-authoring.md) and [examples](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/examples) | [Forge integration](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/integration/forge) |
| Shared value types and diagnostics | [shared](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/src/cbpf/shared) | [shared unit tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/0f4c163a018e9a40813ea685824d7f186974ccfe/tests/unit/shared) |
| Development tooling and evidence | [infrastructure modules](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/modules/README.md) | independently owned module tests, no CAD by default |

Frontend may construct IR; neither owns native execution state. The
engine owns lifecycle, the adapter owns native command translation and
observed runtime identities. Keep authored geometry separate from observed
topology. Do not leak backend handles into neutral intent. A simulated
result is not a native geometry observation.

For current placement, reference, parameter and operation ownership,
read the relevant current sections of the [controlled architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/docs/dhf/architecture/README.md)
and [design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/design-log.md); do not infer behavior from an
early historical step. A material ownership or dependency change needs
approved design impact. See [test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/docs/dhf/architecture/testing.md) for what each
layer may prove.

Next choose the [developer workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0f4c163a018e9a40813ea685824d7f186974ccfe/docs/dhf/architecture/development.md). Look up a feature
or test in the generated reference only when needed; an internal refactor
or failure may start from an architecture owner or a test node instead.

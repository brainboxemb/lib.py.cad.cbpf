# Change 0098 — symbolic placement of native diagonal straight slots (#310)

Maintainer requested high priority on 2026-12-03. Reserve S74 after S73 (#307), before open paths/arcs and independent sketch transformations. Shift only unaccepted reservations. No production or consumer repository changes.

## Reproduction and bounded contract

Simple MFT worktop catalog #369, S70 pin 2fe9ed89f56c48c2efeeef854a9750df6a4a4465, run 47133434449 reports "Symbolic straight slot endpoints require a shared horizontal or vertical coordinate expression." The consumer moves a fixed 45-degree native slot by symbolic pitch in both sketch axes, then patterns and mirrors it.

```python
with Sketch("Clamp slots", plane=board.face(Faces.TOP)) as slots:
    seed = SlotCenterToCenter2D(
        (0, 0), (80 / sqrt(2), 80 / sqrt(2)), 24
    ).move(x=pitch_mm, y=pitch_mm)
    row = slots.linear_pattern(
        seed, count=2, spacing=2 * sqrt(2) * pitch_mm - 80,
        direction=Vector(1, 1, 0),
    )
    left = slots.mirror(row, Axis.Y)
    slots.mirror(row, Axis.X)
    slots.mirror(left, Axis.X)
board = board - slots.extrude(through_all=True)
```

Preserve fixed local endpoints, length and angle independently from symbolic rigid translation. Inspect the existing frontend/IR transform representation and native slot lowering; identify whether endpoint expressions are flattened prematurely or the restriction is genuinely imposed by the native solver. Keep placement expressions and native associations; do not introduce backend dependencies into frontend/IR. Prefer existing typed transformation and dimension mechanisms over a parallel slot-specific architecture. No polygon/capsule substitute, num() coercion or frozen numeric offsets. Independently varying symbolic diagonal endpoints and variable orientation are separate, unapproved scope. Native feasibility remains unproven.

## Qualification

- Reproduce the failure on the accepted predecessor. Unit/IR checks for numeric diagonal, symbolic X/Y translation (including distinct parameters), unchanged endpoints and width, and prior horizontal/vertical symbolic cases. Unsupported general symbolic endpoints retain a clear diagnostic.
- Compare native seed against a fixed numeric reference: exact center distance, width, angle and center placement; verify one native slot identity and no synthetic outline. Test non-45-degree fixed orientation as a regression/general rigid placement check.
- Qualify the exact consumer linear pattern and both mirrors, including mirror-of-mirror, native identity and through-all feature. Verify eight slots with independent expected positions/orientations and solid comparison.
- Save/reopen; edit pitch to at least two valid alternate values without rerunning Forge. Check all centers, spacing, angle, width, cut volume and feature identities after each edit. Verify geometry against independently evaluated numeric references. Keep historical steps unchanged.
- Compare pinned production authoring contract and known limitations in the S74 design log; document supported and deferred cases. Cheap checks first, then native focused tests and full exact-head/permanent gates.

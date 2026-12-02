# Change 0074 — Flat parametric M8 mounting rail (S51)

Status: approved consumer scope #175, requested 2026-12-02. Implementation #225, qualification pending. Depends on accepted S50.

## Model contract

Use catalog dimensions from brainboxemb/2026-011-02.cad.solidcraft models/components/mounting_rail_m8/scpf/model.py. This step is deliberately a flat 27 mm × length × 1.25 mm strip; folds and grouped feature patterns are outside scope. Fixed Y=0 start and Z=0 bottom. Initial length 250 mm; only length_mm is published. Use SlotOverall2D for the 10 × 6.4 and 15 × 8.4 openings, Circle2D(d=12.5) for round holes. Cut three independently associative native sketch patterns through the strip. Start positions along Y: 12.5, 37.5 and 87.5; pitches 50, 100 and 100 mm. Pitch constants retain length units without publishing parameters.

Retain complete openings, including partial repeat units. Counts derived from the last fitting edge:
- round: floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
- longitudinal: floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
- transverse: floor((length_mm - 91.7) / REPEAT_PITCH_MM) + 1

Qualification covers lengths 150, 250, 350, 1000 mm; behavior below the qualified range, especially zero-instance patterns, is not claimed. No Python-generated repeated copies or frozen counts.

## Acceptance

Independent expected IR, initial native closed-body bounds/volume and exact opening centers/radii; verify after saving and reopening and changing length 250→350→150→1000 mm without recompiling. Counts respectively 5/3/2, 7/4/3, 3/2/1 and 20/10/10. Check fixed Y=0 start, X bounds ±13.5, Z bounds 0..1.25, single published length parameter and complete opening identities. Keep absolute volume tolerance 0.0001 mm³ from prior probe. Investigate construction curve identity and count=1 behavior rather than removing those checks. Publish permanent model example and evidence only after full active-step qualification. Keep historical steps immutable and prior probe #179 independent.

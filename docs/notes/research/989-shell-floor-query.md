# Shell-floor support query research (#989)

Diagnostic only. Change 0420 delegates absolute Hole geometry to
SolidCraft. Boss.on is a separate support-binding operation: retain
the exact authored floor lineage and measured support height.
No change to the Boss contract or implementation is authorized.

Compare the current exact world-ray query with inspect.classify_points
on the pinned SolidCraft 0.61.0 image. Use the existing test fixtures,
a rectangular shelled body with a floor bore and a coplanar exterior
tab, and the already exercised rounded tray with an engraved text
counter (multiple exact floor descendants). Record default and
explicitly named point classification for interior, bore mouth,
bore rim, wall intersection, corner, and unrelated coplanar face.
Compare actual names and boundary observations. Confirm no measurement
or document revision changes from the read-only queries.

The classifier's documented contract returns the first containing face
by default and the selected face's normal if named. It does not expose
edge or vertex identity. The kernel supports trimmed face membership;
this does not mean one returned face proves a unique interior.
inspect.measure uses display patch/edge selection and may use a mesh
fallback, so it is not assumed to be an exact topology classifier.

Prefer one kernel-backed query with the required semantics, rather
than reconstructing B-rep membership in CBPF. If the exact interior
rule is retained, characterize the missing information separately
from the actual support identity. If the rule is unnecessary, seek
explicit approval to delegate validity to SolidCraft as for Hole.
Do not change mode-specific modeling semantics, existing acceptance
assertions, dependency pins, or snapshots. The actual Desktop Boss
reproduction remains outstanding.

## Measured headless results — 2026-12-12

SolidCraft 0.61.0, focused CI run 49021812456 at
18ac29241eee8f590e37f2c81de47938e059254a; downloaded artifact
16636709325. Two models and nine point cases executed. Pytest 3.95 s,
backend stage 4.5 s. Both models closed with independently calculated
volume. All queries left the geometry and revision unchanged.

| Point | Default classification | Named floor classification | Existing ray guard |
| --- | --- | --- | --- |
| Floor interior | on, floor | on, floor | accepts face 5 |
| Vent centre | outside | outside | missing entry |
| Vent rim | on, floor | on, floor | ambiguous boundary |
| Wall-floor edge | on, floor | on, floor | incomplete observations |
| Wall-floor corner | on, side wall | on, floor | incomplete observations |
| Exterior coplanar tab | on, different face | refuses wrong face | returns face 13, not floor |
| Inside wall | inside | inside | missing entry |
| Original split floor descendant | on, correct name | accepts only correct descendant | face 12 |
| Text counter floor descendant | on, correct name | accepts only correct descendant | face 21 |

The classifier reliably distinguishes the requested support lineage from
an unrelated coplanar face, void and material interior in these cases.
A named query accepts a point on the correct trimmed boundary, including
a vent rim, wall edge and corner. The default reply can choose a side
face at a corner. Neither is equivalent to the former strict interior
guard. The current headless ray guard also refuses two boundary cases
because the ray response is incomplete. Do not equate this with a
successful exact edge classification.

Recommendation for review: separate the authored support obligation
from the unnecessary kernel-style boundary policy. If the maintainer
agrees that a Boss may be placed on its explicitly requested floor's
boundary when SolidCraft can build it, the named point query is a
candidate; preserve exact lineage and height and let plastic.boss
judge the geometry. For multiple floor descendants, first try the
default result when it identifies a valid descendant; do not silently
choose a wrong face or replace a backend error with another query.
This still needs a measured real Boss creation/saved-edit matrix and
Desktop parity. If strict interior remains required, no one-call
replacement has yet been established. Do not implement a per-face
search over all topology merely to mimic the previous check.

## Additional experiment: delegate Boss geometry, not floor identity

The face-relative IR already permits only the upward direction or an
omitted direction. At a wall junction the default point query may
identify a wall instead of the floor; direct plastic.boss can infer
a different normal. Before recommending a replacement, compare the
actual direct Boss geometry at floor interior, vent rim and wall
junction with direction omitted versus explicit +Z. Use the same tray
and independently known geometry. The query proves membership in
the authored floor; the kernel decides whether the feature can build.
Record geometry/refusal and saved wall/height edits without converting
these diagnostics into new acceptance criteria.

## Measured direct Boss geometry — 2026-12-12

Focused run 49022578149, artifact 16636729965, SolidCraft 0.61.0.
All eight direct commands succeeded, changed only Tray, retained one
closed body and reported no warning or timeline error.

| Entry | Added mm³, inferred direction | Added mm³, explicit +Z | Inferred cylinder axis |
| --- | ---: | ---: | --- |
| Floor interior | 93.462381 | 93.462381 | +Z |
| Vent rim | 93.462381 | 93.462381 | +Z |
| Wall-floor edge | 51.698433 | 51.698433 | +Z |
| Wall-floor corner | 30.834873 | 31.915087 | -Y |

Explicit +Z produced vertical cylinders in every case. The corner is
therefore a measured reason not to delegate the authored support direction:
the default kernel direction can produce a horizontal boss on the wrong
support without an error. For a face-relative floor boss, preserve the
authored support normal in the command. Absolute Boss behavior is unrelated.

A candidate design, subject to approval of boundary acceptance, is named
trimmed-face membership plus explicit authored support normal, followed by
one kernel Boss operation. Retain the current lineage, floor height and
unsupported-support refusals. Do not treat successful direct operations
as evidence of saved wall/height edits or Desktop parity; those remain
outstanding. No product behavior has changed.

The follow-up saved-edit probe was added in 0d093da3. Runs 49023110074
and 49023380884 stopped before CAD execution because the event base
was stale after the documentation merge #993. Refreshed the PR base
metadata to current DEV 8afc8ca1. No CI guard was bypassed; the
saved-edit probe has not yet been measured.

## Saved model support evidence — 2026-12-12

The independent interior support experiment passed in focused run
49023588207 and again in 49025245655 at 1d71abd1. With an explicit
+Z direction, an interior Boss of diameter 6, bore 2.5 and editable
height follows the 60 x 40 x 20 mm shell floor when wall thickness
changes 2 to 3 to 2 mm. Height changes 4 to 5 to 4 mm; each closed
volume matches the shell-volume formula plus the annular Boss volume.
Exact point classifications below/above the bore floor and Boss top
confirm the expected support height after reopen and edits.

All eleven focused CAD cases passed. The first run failed two
verification-module cases due to the missing Given/When/Then test
description. Corrected only the docstring. The repeat passed all
93 verification-module tests. No geometry assertion was changed.

Review proposal: permit the boundary of the explicitly authored floor
when SolidCraft accepts the Boss, pass its upward normal explicitly,
and replace the ray-based entry guard with a named trimmed-face
classification. Reject an unrelated coplanar face, a point outside the
trimmed floor, a non-upward support and ambiguous authored ownership.
Do not change absolute Boss.at. This proposal is not implemented.
Actual Desktop Boss reproduction and direct query parity remain open;
interior saved edits do not prove that a wall edit at a boundary
preserves the intended attachment.

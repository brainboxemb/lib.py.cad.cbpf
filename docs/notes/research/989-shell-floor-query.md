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

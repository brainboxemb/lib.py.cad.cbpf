# Change 0234 — Coordinate-named candidate evidence

Real #540 qualification 47651279575 passed and uploaded the scoped artifact
15988801814 (40,409,620 bytes). The trusted collector then rejected it in
run 47651755234 because a real generated example folder contains coordinate
tuples: step0107/examples/inferred_hole_0_(0, 0, -5)/native-sessions/launch.z2aWr0.
No candidate evidence refs changed. The accepted S107 evidence tree contains
21 files with these names; the only additional characters are parentheses,
comma and space. This is not a geometry or qualification failure.

Keep the exact summary/step top-level allowlist, path traversal protection,
hidden path rejection, symlink/size/provenance checks and data-only publication.
Allow only the observed three extra printable characters (space, comma,
parentheses) in canonical step paths. Reject path aliases and leading/trailing
spaces, never execute artifact contents. Add targeted positive and negative
archive fixtures. The existing artifact from #540 can be retried after this
trusted-main repair; no repeat of the native model qualification is needed
for the same exact candidate. Release the claim while repairing the
publisher, then reclaim only when the slot is available.

Independent narrow stable hotfix before final alias retirement. Sync with the
remaining maintenance integration; no S108 modeling or frozen evidence change.

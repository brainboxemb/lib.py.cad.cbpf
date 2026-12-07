# Step0120 — Native Hinge revolute joint

Change 0284, #412. Accepted S119 180869b7, permanent run 47853121452,
exact archive a0821354. SolidCraft 0.57.0 and production SCPF parity pin
538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Restore the actual catalog Hinge
named AnchorFrame and explicit revolute attach behavior, using the existing
component/occurrence owner model, neutral intent, plan and native commands.
No change to existing joint-free placement or geometry. Initially support
fixed explicit/named leaf frames, exact sibling endpoints and literal
initial angle/limits. Rigid/as-built default parity, other joint kinds,
topology anchors, symbolic frames, joint chains and copying attached
assemblies remain deferred. Native original hinge geometry, independent
motion oracle and reopen are acceptance obligations, not assumed proof.

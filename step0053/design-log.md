# Step0053 design log

Change 0077; production v0.30.1 pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Preserve existing public constructors, authored positions, expressions, operation history and serialized IR; actual topology stays in backend. First slice moves primitive analytical support and orientation to typed objects under ir/primitives3d, with common anchor behavior. Keep the existing ShapeIR composition contract. Later slices separate operation/profile ownership and frontend domains; shared backend extraction follows. No new geometry or backend support claimed. S52 remains the required predecessor; no historical snapshot changes.

Frontend grouping: components (including scoped parameter binding), named features and rotation argument handling have domain-owned packages. Public Shape methods and forge imports stay unchanged. No duplicate compatibility implementation or generic mixin introduced. Remaining mixed Shape/Sketch responsibilities need subsequent qualified slices.

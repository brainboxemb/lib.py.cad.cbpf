# Step0053 design log

Change 0077; production v0.30.1 pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Preserve existing public constructors, authored positions, expressions, operation history and serialized IR; actual topology stays in backend. First slice moves primitive analytical support and orientation to typed objects under ir/primitives3d, with common anchor behavior. Keep the existing ShapeIR composition contract. Later slices separate operation/profile ownership and frontend domains; shared backend extraction follows. No new geometry or backend support claimed. S52 remains the required predecessor; no historical snapshot changes.

Frontend grouping: components (including scoped parameter binding), named features and rotation argument handling have domain-owned packages. Public Shape methods and forge imports stay unchanged. No duplicate compatibility implementation or generic mixin introduced. Remaining mixed Shape/Sketch responsibilities need subsequent qualified slices.

Authored-origin ownership: Boolean and source operations implement a real common neutral contract. Copy/rename/rotate/pattern/edge modifier/Hole preserve source origin; move and mirror override; Boolean follows its left operand. ShapeIR no longer enumerates each concrete operation for this behavior. Attachment/alignment numeric resolution remains a separate known limitation. No native topology evaluation was added.

Planar ownership: split profile objects into ir/primitives2d by domain; SketchIR now owns only sketch composition and operation ordering, with compatibility exports for existing imports. Planar Boolean/move intent is under operations. The shared ProfileIR contract is abstract; coordinate validation is neutral, not a topology solver. No change to serialized types or native lowering.

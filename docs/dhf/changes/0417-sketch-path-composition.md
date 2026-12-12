# Change 0417 — Sketch path composition (S151)

Refs #947 and #959. S150 #971 is permanently qualified in 49002012452;
source `4a75cb71c01d2b096219bd10681bd0fe6fa2713d`, identical
snapshot `007ce7f4f05aba6c7c37d836c808460d662e9f42`, Extended
49002668904 passed. DEV includes its closeout #973.

## Objective and compatibility

Use the existing exact three-point segment for open as well as closed
authored paths, retaining the shared vertex and curve ownership contract.
Keep existing fixed-endpoint tangent arcs and their serialization unchanged.
Do not add public syntax, change Path2D inheritance, close an open path
implicitly, or add another sketch execution route. No catalog migration.

Production comparison: SCPF `127bfc01a03abe3e3590b6366e44162e8a2c846e`
has a general SketchChainIR segment vocabulary, but its public open builder
accepts fixed-endpoint tangent arcs, while closed paths accept through/center
arcs. The CBPF internal related open three-point path is a bounded extension,
not evidence of general production parity. Public owner-local authoring
proposals remain unapproved.

## Implementation and acceptance

1. Share neutral three-point validity checks with ContourIR; retain
   exact open member order and the terminal point without wraparound.
   Refuse duplicate endpoints, collinear through points and symbolic
   solver seeds. Legacy fixed-endpoint tangent segments remain excluded
   from the related seed route.
2. Translate the same three-point segment with the existing arc command;
   reuse related seed suppression, observed endpoint order and exact
   connectivity. Keep coordinate-driven line and tangent commands
   unchanged. Explicit three-point open arcs initially require related
   numeric seed intent; do not claim independent coordinate-driven
   edit behavior.
3. Prove open line/arc geometry in both directions, including shared
   endpoint identity, independently driven length/radius/sweep, saved
   edits and reopen. Prove arc-to-line continuation and major arc geometry.
4. Evaluate generic sheet contour consumption with the existing
   SheetContourFlangeIR, exact curve IDs and independent roll geometry,
   including the proposed 262-degree return curl. Keep closed-solid
   extrusion/revolution guards, line-only sheet path flange and fold
   limits unchanged. No special consumer formula or extrusion substitute.
5. Full Ready, policy merge, permanent primary and immutable archive.
   Record any unsupported measured case rather than relaxing assertions.

Research and independent geometry proposals are in #948,
`docs/notes/research/p2-sketch-composition-association-s147.md`.
Pinned SolidCraft 0.61.0. No new public authoring contract is approved.

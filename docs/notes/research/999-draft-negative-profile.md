# Draft on an offset negative extrusion — research (#999)

Diagnostic continuation of #1000, based on the merged S155 source
`b26e7ee52e4f24474c2ec26fea94b6eeb31a364a`. Do not merge this
research or advance the active step. Public Draft selection remains
cardinal until a new contract is approved and qualified.

The Acrylic Letter Clamp uses offset YZ sketches extruded in the
negative X direction. The previously successful named profile-side
witness used an unshifted positive extrusion. Test the actual missing
orientation with the existing named contour observations, using the
actual sketch curve IDs and the intersection of exact cap face pairs.
Use the identified two straight sloping faces in the SolidCraft Draft
command, not point guesses. Retain the unrelated body.

Use a trapezoid centered at Y=-15 mm, bottom half-width 6 mm,
height 6 mm, top half-width 3 mm and outer X=24 mm. Length L
is an independent parameter; the prism spans X=24-L to X=24.
For pull -X and neutral X=a, its expected half-width at (x,z) is

    6 - 0.5*z - (a-x)*sqrt(1.25)*tan(angle).

The expected closed volume is

    L*54 - 12*L*(a-24+L/2)*sqrt(1.25)*tan(angle).

Check both flank sections at interior sample stations, both X caps
and the unchanged top/bottom planes, the neutral section where it
lies inside the solid, closed volume and unchanged unrelated body.
Edit signed angle, source length and the construction-plane offset
using the existing parameter commands, including save/reopen and
restore. Preserve the existing numerical tolerances.

This only establishes direct SolidCraft behavior and the existing
cap-provenance mapping for a negative extrusion. It does not qualify
public SegmentReference selection, the male key's separate vertical
neck faces, or the complete cut/join pattern and mating clearance.
Do not modify consumer geometry, SCPF, the public API or acceptance
gates. The earlier #1000 research branch is preserved unchanged.

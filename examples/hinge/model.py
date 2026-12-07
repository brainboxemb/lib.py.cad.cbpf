from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    def anchors(self):
        return {
            "hinge_axis": AnchorFrame(
                origin=(0, 33, 4), z=(1, 0, 0), x=(0, 0, -1)
            )
        }

    def build(self):
        plate = Box(40, 30, 3, anchor=Anchor.BOTTOM).move(x=20, y=15)
        knuckle = Cylinder(d=8, h=40, axis=Axis.X, anchor=Anchor.LEFT).move(
            y=33, z=4
        )
        return plate + knuckle


leaf_a = HingeLeaf(name="LeafA")
leaf_b = HingeLeaf(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b

from forge import (
    Box,
    Faces,
    Sketch,
    SlotArcCenter2D,
    SlotArcThreePoint2D,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
)

plate = Box(160, 120, 5)
with Sketch("Slot family", plane=plate.face(Faces.TOP)) as slots:
    SlotCenterToCenter2D((-60, -35), (-40, -35), 8)
    SlotOverall2D((-10, -35), (20, -35), 8)
    SlotCenterPoint2D((55, -35), (65, -35), 8)
    SlotArcThreePoint2D((-50, 25), (-35, 38), (-20, 25), 8)
    SlotArcCenter2D((40, 25), (52, 25), 8, sweep=120)

model = plate - slots.extrude(through_all=True)

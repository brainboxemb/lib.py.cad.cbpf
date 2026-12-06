from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
)

with Component("SamplePlate") as model:
    Box(80, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={"iso": DrawingView(at=(220, 130), visual_style="shaded")},
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-40, 0, 0),
            (40, 0, 0),
            direction="horizontal",
        ),
    ),
)

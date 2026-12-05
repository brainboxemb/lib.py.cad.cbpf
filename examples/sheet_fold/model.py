from forge import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))

from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)

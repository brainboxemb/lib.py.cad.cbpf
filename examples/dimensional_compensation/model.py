from cbpf import Box, Compensation, c_grow, c_shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(c_grow(nominal_mm, SLIDE), c_shrink(nominal_mm, PRINT), 4)

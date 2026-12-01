# Step0018 — Occurrence placement

~~~python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
~~~

One definition and three independent placements. Copy inherits the source
pose at the time of copying. Move and rotate are relative; at is absolute.
No mirrored occurrence or geometric deep copy. See change 0041.

"""Trusted model probe fixture: positive but physically impossible wall."""

from forge import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(40, open=Faces.TOP)

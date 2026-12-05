from forge import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    other = board.copy(name="Second")
    other.at(x=80)

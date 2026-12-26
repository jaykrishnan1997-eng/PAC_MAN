import sys


def _find_free_cell(data, location: list[int, int]):
    """ Given a cell, find a nearest free cell available 
    search in square blocks"""
    dt = 0

    while dt < max(len(data.map[0]), len(data.map)):
        for x in range(location[0] - dt, location[0] + dt + 1):
            for y in range(location[1] - dt, location[1] + dt + 1):
                if 0 <= x < len(data.map[0]) and 0 <= y < len(data.map):
                    if data.map[y][x] != 15:
                        return [x, y]
        dt += 1

    print("Invalid positions within maze")
    sys.exit(0)


class Pacman:
    def _init__(self, data):
        self.initial_position = _find_free_cell[
            data,
            [len(data.map[0]) // 2, len(data.map) // 2]]
        self.current_position = _find_free_cell[
            data,
            [len(data.map[0]) // 2, len(data.map) // 2]]


class Ghosts:
    def __init__(self, data):
        self.ghosts = []

    class Blinky:
        def __init__(self, data):
            self.initial_position = _find_free_cell[
                data,
                [0, 0]]
            self.current_position = _find_free_cell[
                data,
                [0, 0]]
            self.edible = 0

    class Clyde:
        def __init__(self, data):
            self.initial_position = _find_free_cell[
                data,
                [len(data.map[0]) - 1, 0]]
            self.current_position = _find_free_cell[
                data,
                [len(data.map[0]) - 1, 0]]
            self.edible = 0

    class Inky:
        def __init__(self, data):
            self.initial_position = _find_free_cell[
                data,
                [0, len(data.map) - 1]]
            self.current_position = _find_free_cell[
                data,
                [0, len(data.map) - 1]]
            self.edible = 0

    class Pinky:
        def __init__(self, data):
            self.initial_position = _find_free_cell[
                data,
                [len(data.map[0]) - 1, len(data.map) - 1]]
            self.current_position = _find_free_cell[
                data,
                [len(data.map[0]) - 1, len(data.map) - 1]]
            self.edible = 0

    def _move(self, ghost):
        ...

    def _respawn(self, ghost):
        ...

    def _edible(self, ghost):
        ...


class Gums:

    class Pacgums:
        ...

    class Super_pacgum:
        ...

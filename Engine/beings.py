import sys
import time
import random
from Engine.utils import _solve, DIRECTIONS


def _find_free_cell(data, location: list[int, int], forbidden=None):
    """ Given a cell, find a nearest free cell available 
    search in square blocks"""
    dt = 0

    if forbidden is None:
        forbidden = []

    max_distance = max(
        location[0],
        len(data.map[0]) - 1 - location[0],
        location[1],
        len(data.map) - 1 - location[1]
    )

    while dt <= max_distance:
        for x in range(location[0] - dt, location[0] + dt + 1):
            for y in range(location[1] - dt, location[1] + dt + 1):

                # only check outer boundary to skip rechecking same cell
                if abs(x - location[0]) != dt and abs(y - location[1]) != dt:
                    continue

                if 0 <= x < len(data.map[0]) and 0 <= y < len(data.map):
                    if data.map[y][x] != 15 and [x, y] not in forbidden:
                        return [x, y]
        dt += 1

    print("Invalid positions within maze")
    sys.exit(1)


class Pacman:
    def __init__(self, data):
        self.data = data
        self.direction = 0

        self.initial_position = _find_free_cell(
            data,
            [len(data.map[0]) // 2, len(data.map) // 2])

        self.current_position = self.initial_position.copy()

    def move(self, key: int | None):
        """ Keys are 1(up), 2(right), 4(down), 8(left), if keys are pressed
        move the pacman to the current cell if movable"""

        x, y = self.current_position

        if key == 1 and not (self.data.map[y][x] & 1):
            self.current_position[1] -= 1
            self.direction = key

        elif key == 2 and not (self.data.map[y][x] & 2):
            self.current_position[0] += 1
            self.direction = key

        elif key == 4 and not (self.data.map[y][x] & 4):
            self.current_position[1] += 1
            self.direction = key

        elif key == 8 and not (self.data.map[y][x] & 8):
            self.current_position[0] -= 1
            self.direction = key


class Ghosts:
    def __init__(self, data):
        self.data = data

        self.ghosts = [
            self.Blinky(data),
            self.Clyde(data),
            self.Inky(data),
            self.Pinky(data)
        ]
        self.cooldown = 0

    def make_edible(self):
        self.cooldown = time.monotonic() + 8

        for ghost in self.ghosts:
            ghost.edible = 1

    def update_cooldown(self):
        if self.cooldown and time.monotonic() >= self.cooldown:
            self.cooldown = 0

            for ghost in self.ghosts:
                ghost.edible = 0

    def check_collision(self):
        pacman_position = self.data.pac_man.current_position

        for ghost in self.ghosts:
            if ghost.current_position == pacman_position:

                if ghost.edible:
                    self._eat_ghost(ghost)
                else:
                    self.data.configuration.lives -= 1

                    self.data.pac_man.current_position = (
                        self.data.pac_man.initial_position.copy()
                    )

                    for current_ghost in self.ghosts:
                        self._respawn(current_ghost)

                    return

    class Blinky:
        def __init__(self, data):
            self.direction = 0
            self.initial_position = _find_free_cell(
                data,
                [0, 0],
                [data.pac_man.current_position]
            )
            self.current_position = self.initial_position.copy()
            self.edible = 0

    class Clyde:
        def __init__(self, data):
            self.direction = 0
            self.initial_position = _find_free_cell(
                data,
                [len(data.map[0]) - 1, 0],
                [data.pac_man.current_position]
            )
            self.current_position = self.initial_position.copy()
            self.edible = 0

    class Inky:
        def __init__(self, data):
            self.direction = 0
            self.initial_position = _find_free_cell(
                data,
                [0, len(data.map) - 1],
                [data.pac_man.current_position]
            )
            self.current_position = self.initial_position.copy()
            self.edible = 0

    class Pinky:
        def __init__(self, data):
            self.direction = 0
            self.initial_position = _find_free_cell(
                data,
                [len(data.map[0]) - 1, len(data.map) - 1],
                [data.pac_man.current_position]
            )
            self.current_position = self.initial_position.copy()
            self.edible = 0

    def _move(self, ghost):
        target = self._get_target(ghost)

        path = _solve(
            self.data.map,
            ghost.current_position,
            tuple(target)
        )

        if not path:
            return

        direction = path[0]

        for name, bit, (dx, dy) in DIRECTIONS:
            if name == direction:
                ghost.current_position[0] += dx
                ghost.current_position[1] += dy
                ghost.direction = bit
                break

    def move(self):
        for ghost in self.ghosts:
            self._move(ghost)

    def _respawn(self, ghost):
        ghost.current_position = ghost.initial_position.copy()
        ghost.direction = 0
        ghost.edible = 0

    def _eat_ghost(self, ghost):
        self.data.current_score += self.data.configuration.points_per_ghost
        self._respawn(ghost)

    # For Clyde
    def _radar(self, ghost):
        """ Given a cell, find a nearest free cell available
        search in square blocks"""
        dt = 0

        location = ghost.current_position

        max_distance = max(
            location[0],
            len(self.data.map[0]) - 1 - location[0],
            location[1],
            len(self.data.map) - 1 - location[1]
        )

        while dt <= 3 and dt <= max_distance:
            for x in range(location[0] - dt, location[0] + dt + 1):
                for y in range(location[1] - dt, location[1] + dt + 1):

                    # only check outer boundary to skip rechecking same cell
                    if abs(x - location[0]) != dt and abs(y - location[1]) != dt:
                        continue

                    if 0 <= x < len(self.data.map[0]) and 0 <= y < len(self.data.map):
                        if [x, y] == self.data.pac_man.current_position:
                            return True
            dt += 1
        return False

    def _get_clyde_target(self, ghost):
        if self._radar(ghost):
            return ghost.initial_position
        else:
            return self.data.pac_man.current_position

    #  For Inky
    def _get_inky_target(self, ghost):
        pacman = self.data.pac_man
        blinky = self.ghosts[0]

        px, py = pacman.current_position
        bx, by = blinky.current_position

        # find two cell ahed of pacman
        if pacman.direction == 1:
            py -= 2
        if pacman.direction == 2:
            px += 2
        if pacman.direction == 4:
            py += 2
        if pacman.direction == 8:
            px -= 2

        # Double the vector from blinky to that point
        return _find_free_cell(self.data, [2 * px - bx, 2 * py - by])

    #  For Pinky
    def _get_pinky_target(self, ghost):
        pacman = self.data.pac_man

        px, py = pacman.current_position

        # find two cell ahed of pacman
        if pacman.direction == 1:
            py -= 2
        if pacman.direction == 2:
            px += 2
        if pacman.direction == 4:
            py += 2
        if pacman.direction == 8:
            px -= 2

        # Double the vector from blinky to that point
        return _find_free_cell(self.data, [px, py])

    # channel for all ghosts
    def _get_target(self, ghost):

        if isinstance(ghost, self.Blinky):
            return self.data.pac_man.current_position
        elif isinstance(ghost, self.Clyde):
            return self._get_clyde_target(ghost)
        elif isinstance(ghost, self.Inky):
            return self._get_inky_target(ghost)
        elif isinstance(ghost, self.Pinky):
            return self._get_pinky_target(ghost)


class Gums:
    def __init__(self, data):
        self.data = data
        self.gums = []
        self._generate_gums()

    def _generate_gums(self):

        occupied = {
            tuple(self.data.pac_man.current_position)
        }

        for ghost in self.data.ghosts.ghosts:
            occupied.add(tuple(ghost.current_position))

        available = []

        for y in range(len(self.data.map)):
            for x in range(len(self.data.map[0])):
                if self.data.map[y][x] != 15 and (x, y) not in occupied:
                    available.append([x, y])

        corners = [
            [0, 0],
            [len(self.data.map[0]) - 1, 0],
            [0, len(self.data.map) - 1],
            [len(self.data.map[0]) - 1, len(self.data.map) - 1]
        ]

        super_positions = []

        for corner in corners:
            if not available:
                break
            position = min(
                available,
                key=lambda cell: (
                    (cell[0] - corner[0]) ** 2
                    + (cell[1] - corner[1]) ** 2
                )
            )
            super_positions.append(position)
            available.remove(position)

        for position in super_positions:
            gum = self.SuperPacgum(
                position,
                self.data.configuration.points_per_super_pacgum
            )
            self.gums.append(gum)
        remaining = max(
            0,
            self.data.configuration.pacgum - len(super_positions)
        )

        random.shuffle(available)

        for position in available[:remaining]:
            gum = self.Pacgum(
                position,
                self.data.configuration.points_per_pacgum
            )
            self.gums.append(gum)

    def collect(self):
        pacman_position = self.data.pac_man.current_position

        for gum in self.gums:
            if gum.position == pacman_position:
                self.data.current_score += gum.points

                if isinstance(gum, self.SuperPacgum):
                    self.data.ghosts.make_edible()

                self.gums.remove(gum)
                return gum
        return None

    class Pacgum:
        def __init__(self, position, points):
            self.position = position
            self.points = points

    class SuperPacgum:
        def __init__(self, position, points):
            self.position = position
            self.points = points

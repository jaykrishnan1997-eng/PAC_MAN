import sys
import random
from collections import deque

DIRECTIONS = [
    ("N", 1, (0, -1)),
    ("E", 2, (1, 0)),
    ("S", 4, (0, 1)),
    ("W", 8, (-1, 0)),
]


# BFS: Theseus
def _bfs_came_from(
    grid, start, end
) -> dict[tuple[int, int], tuple[tuple[int, int], str]]:

    start = tuple(start)
    end = tuple(end)

    height = len(grid)
    width = len(grid[0])

    queue = deque([start])
    visited = {start}
    came_from: dict[tuple[int, int], tuple[tuple[int, int], str]] = {}

    while queue:
        current = queue.popleft()

        if current == end:
            break

        x, y = current

        for dir, bit, (dx, dy) in DIRECTIONS:
            # open wall check. if yes wall is open so walkable
            if not (grid[y][x] & bit):
                neighbor = (x + dx, y + dy)

                # skipping off grid (entry and exit doorway)
                if not (
                    0 <= neighbor[0] < width and
                    0 <= neighbor[1] < height
                ):
                    continue

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    came_from[neighbor] = (current, dir)

    if end not in came_from and start != end:
        return None

    return came_from


def _solve(grid, start, end) -> list[str]:

    start = tuple(start)
    end = tuple(end)

    if start == end:
        return []

    came_from = _bfs_came_from(grid, start, end)

    if came_from is None:
        return None

    path: list[str] = []
    current = end

    while current != start:
        parent, direction = came_from[current]
        path.append(direction)
        current = parent

    path.reverse()

    return path

#     def _path_cell_ids(self) -> set[int]:
#         start = self._entry_coord
#         end = self._exit_coord
#         if start == end:
#             return {self._cell_id(*start)}
#         came_from = self._bfs_came_from()
#         cells = {end}
#         current = end
#         while current != start:
#             parent, _ = came_from[current]
#             cells.add(parent)
#             current = parent
#         return {self._cell_id(x, y) for (x, y) in cells}


#  2. method to verify if the created maze is consistent, ie the properties
#  of each cell agrees with the nearby cell
def verify_coherence(grid: list[list[int]]) -> None:
    # Returns a list of error messages for any incoherent wall pairs found.
    errors = []

    if not grid or not grid[0]:
        print("Map is empty. Exiting the program")
        sys.exit(1)

    width = len(grid[0])
    height = len(grid)

    for row in grid:
        if len(row) != width:
            print("Map is not rectangular. Exiting the program")
            sys.exit(1)

    for y in range(height):
        for x in range(width):
            #  checking east neighbor
            if x < width - 1:
                east_cell = grid[y][x + 1]
                current_cell = grid[y][x]
                if bool(current_cell & 2) != bool(east_cell & 8):
                    errors.append(f"E wall of ({x},{y}) is broken")
            #  checking south neightbor
            if y < height - 1:
                south_cell = grid[y + 1][x]
                curr_cell = grid[y][x]
                if bool(curr_cell & 4) != bool(south_cell & 1):
                    errors.append(f"S wall of ({x},{y}) is broken")

    if errors:
        print("Map is not coherent. Exiting the program")
        for error in errors:
            print(error)
        sys.exit(1)

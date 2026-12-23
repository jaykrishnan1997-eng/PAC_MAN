
# import random
# from collections import deque

# DIRECTIONS = [
#     ("N", 1, (0, -1)),
#     ("E", 2, (1, 0)),
#     ("S", 4, (0, 1)),
#     ("W", 8, (-1, 0)),
# ]



# # BFS: Theseus
# def _bfs_came_from(
#     self
# ) -> dict[tuple[int, int], tuple[tuple[int, int], str]]:
#     start = self._entry_coord
#     end = self._exit_coord
#     queue = deque([start])
#     visited = {start}
#     came_from: dict[tuple[int, int], tuple[tuple[int, int], str]] = {}

#     while queue:
#         current = queue.popleft()
#         if current == end:
#             break
#         x, y = current
#         for dir, bit, (dx, dy) in DIRECTIONS:
#             # open wall check. if yes wall is open so walkable
#             if self._grid[y][x] & bit == 0:
#                 neighbor = (x + dx, y + dy)
#                 # skipping off grid (entry and exit doorway)
#                 if not (
#                     0 <= neighbor[0] < self._width and
#                     0 <= neighbor[1] < self._height
#                 ):
#                     continue
#                 if neighbor not in visited:
#                     visited.add(neighbor)
#                     queue.append(neighbor)
#                     came_from[neighbor] = (current, dir)

#     if end not in came_from and start != end:
#         raise ValueError(f"No path found between {start} and {end}")
#     return came_from

# def _solve(self) -> list[str]:
#     start = self._entry_coord
#     end = self._exit_coord
#     if start == end:
#         return []
#     came_from = self._bfs_came_from()
#     path: list[str] = []
#     current = end
#     while current != start:
#         parent, direction = came_from[current]
#         path.append(direction)
#         current = parent

#     path.reverse()
#     return path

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


# # part of 3x3 check for forbidden coridors
# def _has_open_3x3(self, x0: int, y0: int) -> bool:
#     # Check horizontal connections
#     for dy in range(3):
#         for dx in range(2):
#             # East wall exist
#             if self._grid[y0 + dy][x0 + dx] & 2:
#                 return False
#     # Check vertical connections
#     for dx in range(3):
#         for dy in range(2):
#             # South wall exist
#             if self._grid[y0 + dy][x0 + dx] & 4:
#                 return False
#     return True



# # # #######################CHECKS####################################

# # 1. check for 3x3 open block to run through every possible cases
# # 3x3 or more ccoridor validator
# def find_open_3x3_blocks(maze: MazeGenerator) -> list[tuple[int, int]]:
#     violations = []
#     for x0 in range(maze._width - 2):
#         for y0 in range(maze._height - 2):
#             if maze._has_open_3x3(x0, y0):
#                 violations.append((x0, y0))
#     return violations


# #  2. method to verify if the created maze is consistent, ie the properties
# #  of each cell agrees with the nearby cell
# def verify_coherence(grid: list[list[int]]) -> list[str]:
#     # Returns a list of error messages for any incoherent wall pairs found.
#     errors = []
#     width = len(grid[0])
#     height = len(grid)
#     for y in range(height):
#         for x in range(width):
#             #  checking east neighbor
#             if x < width - 1:
#                 east_cell = grid[y][x + 1]
#                 current_cell = grid[y][x]
#                 if bool(current_cell & 2) != bool(east_cell & 8):
#                     errors.append(f"E wall of ({x},{y}) is broken")
#             #  checking south neightbor
#             if y < height - 1:
#                 south_cell = grid[y + 1][x]
#                 curr_cell = grid[y][x]
#                 if bool(curr_cell & 4) != bool(south_cell & 1):
#                     errors.append(f"S wall of ({x},{y}) is broken")
#     return errors

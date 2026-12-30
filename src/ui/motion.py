"""Animate movement between neighboring maze cells."""

from collections import deque


Cell = tuple[int, int]


class CellMotion:
    """Keep the visual path of one moving entity."""

    def __init__(self, duration: float) -> None:
        """Set the number of seconds needed to cross one cell."""
        if duration <= 0:
            raise ValueError("Duration must be positive")

        self.duration = duration
        self.path: deque[Cell] = deque()
        self.elapsed = 0.0

    def reset(self) -> None:
        """Discard unfinished movement after a respawn or level change."""
        self.path.clear()
        self.elapsed = 0.0

    def update(
        self, cell: Cell, dt: float
    ) -> tuple[float, float]:
        """Return the visual position for this frame."""

        if not self.path or cell != self.path[-1]:
            if self.path:
                x, y = self.path[-1]

                if abs(cell[0] - x) + abs(cell[1] - y) != 1:
                    self.reset()

            self.path.append(cell)

        self.elapsed += dt

        while len(self.path) > 1 and self.elapsed >= self.duration:
            self.path.popleft()
            self.elapsed -= self.duration

        if len(self.path) == 1:
            self.elapsed = 0.0
            return self.path[0]

        x1, y1 = self.path[0]
        x2, y2 = self.path[1]

        t = self.elapsed / self.duration

        return x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
"""Define the game state the UI needs to draw one frame."""

from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class GhostSnapshot:
    """Represent the current state of a ghost."""

    home: tuple[int, int]
    pos: tuple[int, int] | None
    mode: str = "CHASE"

@dataclass(frozen=True)
class Snapshot:
    """Store the maze, player position and HUD values for one frame."""

    maze: tuple[tuple[int, ...], ...]  # maze[row][col]
    player: tuple[int, int]  # (col, row)
    score: int
    lives: int
    level: int
    seconds_left: float
    pellets: tuple[tuple[int, int], ...] = ()
    powers: tuple[tuple[int, int], ...] = ()
    ghosts: tuple[GhostSnapshot, ...] = ()

class Session(Protocol):
    """Define the interface between the engine and the UI."""

    def step(self, actions: list[str], dt_seconds: float) -> None:
        ...

    def snapshot(self) -> Snapshot:
        ...
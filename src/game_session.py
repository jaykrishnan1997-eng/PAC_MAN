import time
from collections.abc import Callable

from Engine.beings import Gums
from Engine.model import Data
from src.ui.state import GhostSnapshot, Snapshot


class GameSession:
    """Connect the engine to the UI."""

    TICK_SECONDS = 1.0
    PLAYER_TICK_SECONDS = 0.20

    ACTION_KEYS = {
        "UP": 1,
        "RIGHT": 2,
        "DOWN": 4,
        "LEFT": 8,
    }

    def __init__(
        self,
        data: Data,
        update: Callable[[Data, int | None], None],
    ) -> None:
        """Start with an initialized level."""
        self.data = data
        self._update = update
        self._elapsed = 0.0
        self._seconds_left = float(data.configuration.level_max_time)

        self._source_map: list[list[int]] | None = None
        self._maze: tuple[tuple[int, ...], ...] = ()

        self._player_direction: int | None = None
        self._player_elapsed = 0.0

    def step(self, actions: list[str], dt_seconds: float) -> None:
        """Process key presses, schedule player and ghost movement."""
        data = self.data

        if data.game_status != "playing":
            self._player_direction = None
            self._player_elapsed = 0.0
            return

        updates: list[int | None] = []

        # Remember last direction requested by player
        for action in actions:
            key = self.ACTION_KEYS.get(action)

            if key is not None:
                self._player_direction = key

        # Schedule continous player movement:
        if self._player_direction is not None:
            self._player_elapsed += dt_seconds

            while self._player_elapsed >= self.PLAYER_TICK_SECONDS:
                self._player_elapsed -= self.PLAYER_TICK_SECONDS
                updates.append(self._player_direction)

        # Schedule ghost movement independently.
        self._elapsed += dt_seconds

        while self._elapsed >= self.TICK_SECONDS:
            self._elapsed -= self.TICK_SECONDS
            updates.append(None)

        for key in updates:
            lives = data.configuration.lives
            level = data.current_level

            self._update(data, key)

            if (
                data.game_status != "playing"
                or data.configuration.lives != lives
                or data.current_level != level
            ):
                self._elapsed = 0.0
                self._player_direction = None
                self._player_elapsed = 0.0
                break

        elapsed = time.monotonic() - data.level_start_time
        limit = data.configuration.level_max_time
        self._seconds_left = max(0.0, limit - elapsed)

    def snapshot(self) -> Snapshot:
        """Create an immutable snapshot of the current game state."""
        data = self.data

        if data.map is not self._source_map:
            self._source_map = data.map
            self._maze = tuple(tuple(row) for row in data.map)
            
        pellets: list[tuple[int, int]] = []
        powers: list[tuple[int, int]] = []

        for gum in data.gums.gums:
            col, row = gum.position

            if isinstance(gum, Gums.SuperPacgum):
                powers.append((col, row))
            else:
                pellets.append((col, row))

        ghosts = tuple(
            GhostSnapshot(
                home=tuple(ghost.initial_position),
                pos=tuple(ghost.current_position),
                mode="FLEE" if ghost.edible else "CHASE",
            )
            for ghost in data.ghosts.ghosts
        )

        return Snapshot(
            maze=self._maze,
            player=tuple(data.pac_man.current_position),
            score=data.current_score,
            lives=data.configuration.lives,
            level=data.current_level,
            seconds_left=self._seconds_left,
            pellets=tuple(pellets),
            powers=tuple(powers),
            ghosts=ghosts,
        )
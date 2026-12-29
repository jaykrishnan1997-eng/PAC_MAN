import time
from collections.abc import Callable

from Engine.model import Data


class GameSession:
    """Connect the engine to the UI."""

    TICK_SECONDS = 1.0

    def __init__(
        self,
        data: Data,
        update: Callable[[Data], None]
    ) -> None:
        """Start with an initialized level."""
        self.data = data
        self._update = update
        self._elapsed = 0.0
        self._seconds_left = float(data.configuration.level_max_time)

        self._source_map: list[list[int]] | None = None
        self._maze: tuple[tuple[int, ...], ...] = ()

    def step(self, actions: list[str], dt_seconds: float) -> None:
        """Advance the engine independently of the frame rate."""
        data = self.data

        if data.game_status != "playing":
            return

        self._elapsed += dt_seconds

        while self._elapsed >= self.TICK_SECONDS:
            self._elapsed -= self.TICK_SECONDS
            self._update(data)

            if data.game_status != "playing":
                break

        elapsed = time.monotonic() - data.level_start_time
        limit = data.configuration.level_max_time
        self._seconds_left = max(0.0, limit - elapsed)
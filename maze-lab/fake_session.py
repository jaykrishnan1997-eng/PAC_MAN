from dataclasses import replace

from src.ui.state import Snapshot
from src.ui.window import Visualizer

DIRECTIONS = ("UP", "DOWN", "LEFT", "RIGHT")

class FakeSession:
    """Simulate game state for independent UI development."""

    def __init__(self, maze: list[list[int]]) -> None:
        """Initialize a session with sample game data."""
        self.state = Snapshot(
            maze=tuple(tuple(row) for row in maze),
            player=(6, 5),
            score=0,
            lives=3,
            level=1,
            seconds_left=90.0
        )

        self.directions: list[str] = []

    def snapshot(self) -> Snapshot:
        """Return the current game state."""
        return self.state

    def step(self, actions: list[str], dt_seconds: float) -> None:
        """Process incoming actions and update the sample state."""
        for action in actions:
            if action in DIRECTIONS:
                self.directions.append(action)
            elif action == "SPACE":
                self.state = replace(
                    self.state,
                    score=self.state.score + 10
                )

if __name__ == "__main__":
    from pathlib import Path

    import pygame

    from src.ui.window import Visualizer

    folder = Path(__file__).parent / "generated"
    generated_maze = folder / "maze-14x10-seed42.json"

    visualizer = Visualizer()
    maze = visualizer.load_maze(generated_maze)

    session = FakeSession(maze)

    visualizer.key_actions[pygame.K_SPACE] = "SPACE"

    visualizer.run(session)

    print("Directions:", session.directions)
    print("Score:", session.snapshot().score)
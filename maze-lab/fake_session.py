from dataclasses import replace

from src.ui.state import Snapshot
from src.ui.window import Visualizer

DIRECTIONS = ("UP", "DOWN", "LEFT", "RIGHT")

class FakeSession:
    """Simulate game state for independent UI development."""

    def __init__(self, maze: list[list[int]]) -> None:
        """Initialize a session with sample game data."""
        player = (6, 5)

        last_col = len(maze[0]) - 1
        last_row = len(maze) - 1

        powers = (
            (0, 0),
            (last_col, 0),
            (0, last_row),
            (last_col, last_row),
        )

        excluded = {player, *powers}

        pellets = tuple(
            (col, row)
            for row, line in enumerate(maze)
            for col, cell in enumerate(line)
            if cell != 15 and (col, row) not in excluded
        )
        
        self.state = Snapshot(
            maze=tuple(tuple(row) for row in maze),
            player=player,
            score=0,
            lives=3,
            level=1,
            seconds_left=90.0,
            pellets=pellets,
            powers=powers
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

    before = session.snapshot()

    visualizer.run(session)

    after = session.snapshot()

    print("Directions:", session.directions)
    print("Previous score:", before.score)
    print("Current score:", after.score)
    print("Previous position:", before.player)
    print("Current position:", after.player)
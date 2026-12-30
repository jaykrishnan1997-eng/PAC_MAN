import pygame
import json
from pathlib import Path
from src.ui.state import Session, Snapshot
from math import ceil
from src.ui.motion import CellMotion

NORTH = 1  # 0001
EAST = 2   # 0010
SOUTH = 4  # 0100
WEST = 8   # 1000

class Visualizer:
    """Manage the graphical window and user input."""
    
    def __init__(self) -> None:
        """Initialize the game window."""
        self.width = 800
        self.height = 600
        self.caption = "PAC-MAN"
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.running = True
        pygame.display.set_caption(self.caption)

        self.padding = 20
        self.hud_height = 60

        self.background_color = (0, 0, 0)
        self.wall_color = (0, 100, 255)
        self.wall_thickness = 2
        self.maze: tuple[tuple[int, ...], ...] = ()

        self.key_actions = {
            pygame.K_RIGHT: "RIGHT",
            pygame.K_d: "RIGHT",
            pygame.K_LEFT: "LEFT",
            pygame.K_a: "LEFT",
            pygame.K_UP: "UP",
            pygame.K_w: "UP",
            pygame.K_DOWN: "DOWN",
            pygame.K_s: "DOWN",
            pygame.K_ESCAPE: "ESCAPE"
        }

        pygame.font.init()
        self.hud_font = pygame.font.Font(None, 30)

        self.ghost_colors = (
            (255, 80, 80),    # Red
            (255, 150, 210),  # Pink
            (80, 230, 230),   # Cyan
            (255, 165, 60),   # Orange
        )

        self.player_motion = CellMotion(0.12)

        self.ghost_motions = [
            CellMotion(0.25) for _ in self.ghost_colors
        ]

        self.last_lives: int | None = None

    def load_maze(self, filepath: Path) -> list[list[int]]:
        """Load the generated sample maze."""
        
        with open(filepath, "r") as file:
            data = json.load(file)

        grid: list[list[int]] = data["grid"]
        return grid


    def calculate_layout(self) -> None:
        """Calculate cell size and center the maze in the window."""
        available_width = self.width - 2 * self.padding
        available_height = self.height - self.hud_height - 2 * self.padding

        cell_width = available_width // self.columns
        cell_height = available_height // self.rows

        self.cell_size = min(cell_width, cell_height)
        
        self.maze_width = self.cell_size * self.columns
        self.maze_height = self.cell_size * self.rows

        self.offset_x = (self.width - self.maze_width) // 2
        self.offset_y = (
            self.hud_height
            + (self.height - self.hud_height - self.maze_height) // 2
        )

    def draw_maze_border(self) -> None:
        """Draw the outer boundary of the maze."""
        pygame.draw.rect(
            self.screen,
            self.wall_color,
            (
                self.offset_x,
                self.offset_y,
                self.maze_width,
                self.maze_height
            ),
            self.wall_thickness
        )

    def draw_maze(self) -> None:
        """Draw the maze"""
        
        for row in range(self.rows):
            y = self.offset_y + (self.cell_size * row)
            for col in range(self.columns):
                x = self.offset_x + (self.cell_size * col)
                cell = self.maze[row][col]
                if col < self.columns - 1 and cell & EAST:
                    pygame.draw.line(
                        self.screen,
                        self.wall_color,
                        (x + self.cell_size, y),
                        (x + self.cell_size, y + self.cell_size),
                        self.wall_thickness
                    )
                    
                if row < self.rows - 1 and cell & SOUTH:
                    pygame.draw.line(
                        self.screen,
                        self.wall_color,
                        (x, y + self.cell_size),
                        (x + self.cell_size, y + self.cell_size),
                        self.wall_thickness
                    )

    def draw_hud(self, state: Snapshot) -> None:
        """Draw the current score, lives, level and remaining time."""
        seconds = max(0, ceil(state.seconds_left))

        labels = (
            f"SCORE {state.score:06d}",
            f"LIVES {state.lives}",
            f"LEVEL {state.level}",
            f"TIME {seconds}",
        )

        slot_width = self.width // len(labels)

        for index, label in enumerate(labels):
            text = self.hud_font.render(
                label, True, (255, 255, 255)
            )

            x = index * slot_width + slot_width // 2

            rect = text.get_rect(
                center=(x, self.hud_height // 2)
            )

            self.screen.blit(text, rect)

    def get_cell_center(
        self, col: float, row: float
    ) -> tuple[int, int]:
        """Convert a fractional maze position to pixel coordinates."""
        half_cell = self.cell_size // 2

        x = self.offset_x + round(col * self.cell_size) + half_cell
        y = self.offset_y + round(row * self.cell_size) + half_cell

        return x, y

    def draw_player(self, col: float, row: float) -> None:
        """Draw the player at its current visual position."""
        center = self.get_cell_center(col, row)
        radius = self.cell_size // 3

        pygame.draw.circle(
            self.screen,
            (255, 255, 0),
            center,
            radius
        )

    def draw_pellets(self, state: Snapshot) -> None:
        """Draw regular and power pellets."""
        small = max(1, self.cell_size // 15)
        large = max(small + 1, self.cell_size // 6)

        groups = (
            (state.pellets, small),
            (state.powers, large)
        )

        for positions, radius in groups:
            for col, row in positions:
                center = self.get_cell_center(col, row)

                pygame.draw.circle(
                    self.screen,
                    (255, 220, 180),
                    center,
                    radius
                )

    def draw_ghosts(
        self, state: Snapshot, dt_seconds: float
    ) -> None:
        """Draw ghosts with interpolated movement."""
        size = self.cell_size * 2 // 3
        thickness = max(1, self.cell_size // 12)

        for index, ghost in enumerate(state.ghosts):
            motion = self.ghost_motions[index]

            if ghost.pos is None or ghost.mode == "RETURNING":
                motion.reset()
                continue

            color = self.ghost_colors[index]

            position = motion.update(ghost.pos, dt_seconds)
            center = self.get_cell_center(*position)

            rect = pygame.Rect(0, 0, size, size)
            rect.center = center

            pygame.draw.rect(
                self.screen,
                color,
                rect,
                width=thickness,
                border_radius=size // 4
            )
            
    def handle_key(self, key: int) -> str | None:
        """Translate keyboard input into a game action."""
        return self.key_actions.get(key)

    def handle_events(self) -> list[str]:
        """Collect keyboard actions and process window events."""
        actions: list[str] = []

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                action = self.handle_key(event.key)

                if action == "ESCAPE":
                    self.running = False

                elif action is not None:
                    actions.append(action)

            if not self.running:
                return []

        return actions

    def render(self, state: Snapshot, dt_seconds: float) -> None:
        """Render the current game state with smooth movement."""

        maze_changed = self.maze is not state.maze

        if maze_changed or self.last_lives != state.lives:
            self.player_motion.reset()

            for motion in self.ghost_motions:
                motion.reset()

            self.last_lives = state.lives

        if maze_changed:
            self.maze = state.maze
            self.rows = len(self.maze)
            self.columns = len(self.maze[0])
            self.calculate_layout()

        self.screen.fill(self.background_color)

        self.draw_maze_border()
        self.draw_maze()
        self.draw_hud(state)
        self.draw_pellets(state)
        self.draw_ghosts(state, dt_seconds)

        position = self.player_motion.update(
            state.player, dt_seconds
        )

        self.draw_player(*position)

        pygame.display.flip()

    def run(self, session: Session) -> None:
        """Run the main event loop."""
        clock = pygame.time.Clock()

        try:
            while self.running:
                dt_seconds = clock.tick(60) / 1000.0

                actions = self.handle_events()

                if not self.running:
                    break

                session.step(actions, dt_seconds)

                state = session.snapshot()

                self.render(state, dt_seconds)

        finally:
            pygame.quit()

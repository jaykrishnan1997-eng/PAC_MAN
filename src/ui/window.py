import pygame
import json
from pathlib import Path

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
        self.maze: list[list[int]] = []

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

    def get_cell_center(
        self, col: int, row: int
    ) -> tuple[int, int]:
        """Convert maze coordinates to pixel coordinates."""
        half_cell = self.cell_size // 2

        x = self.offset_x + col * self.cell_size + half_cell
        y = self.offset_y + row * self.cell_size + half_cell

        return x, y

    def draw_player(self, col: int, row: int) -> None:
        """Draw the player at the center of a maze cell."""
        center = self.get_cell_center(col, row)
        radius = self.cell_size // 3

        pygame.draw.circle(
            self.screen,
            (255, 255, 0),
            center,
            radius
        )
            
    def handle_key(self, key: int) -> None:
        """Handle keyboard input."""
        if key == pygame.K_RIGHT:
            print("Right key pressed")

        elif key == pygame.K_LEFT:
            print("Left key pressed")

        elif key == pygame.K_UP:
            print("Up key pressed")

        elif key == pygame.K_DOWN:
            print("Down key pressed")

        elif key == pygame.K_r:
            print("Restart function comes here")

        elif key == pygame.K_ESCAPE:
            self.running = False

    def handle_events(self) -> None:
        """Process window and keyboard events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                self.handle_key(event.key)

            if not self.running:
                return

    def render(self) -> None:
        """Render the current game state."""
        self.screen.fill(self.background_color)
        self.draw_maze_border()
        self.draw_maze()
        self.draw_player(6, 5)
        pygame.display.flip()

    def run(self) -> None:
        """Run the main event loop."""
        clock = pygame.time.Clock()

        # TODO: Integrate maze generation with the game engine.
        project_root = Path(__file__).resolve().parents[2]
        folder = project_root / "maze-lab" / "generated"
        generated_maze = folder / "maze-14x10-seed42.json"
        self.maze = self.load_maze(generated_maze)

        self.rows = len(self.maze)
        self.columns = len(self.maze[0])

        self.calculate_layout()

        try:
            while self.running:
                self.handle_events()

                if not self.running:
                    break

                self.render()
                clock.tick(60)

        finally:
            pygame.quit()

if __name__ == "__main__":
    visualizer = Visualizer()
    visualizer.run()

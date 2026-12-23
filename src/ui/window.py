import pygame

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

        self.columns = 14
        self.rows = 10
        self.padding = 20
        self.hud_height = 60

        self.calculate_layout()

        self.background_color = (0, 0, 0)
        self.wall_color = (0, 100, 255)
        self.wall_thickness = 2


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

    def draw_grid(self) -> None:
        """Draw the maze grid."""
        for row in range(self.rows + 1):
            y = self.offset_y + row * self.cell_size

            pygame.draw.line(
                self.screen,
                self.wall_color,
                (self.offset_x, y),
                (self.offset_x + self.maze_width, y),
                self.wall_thickness
            )

        for col in range(self.columns + 1):
            x = self.offset_x + col * self.cell_size

            pygame.draw.line(
                self.screen,
                self.wall_color,
                (x, self.offset_y),
                (x, self.offset_y + self.maze_height),
                self.wall_thickness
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
        # self.draw_maze_border()
        self.draw_grid()
        pygame.display.flip()

    def run(self) -> None:
        """Run the main event loop."""
        clock = pygame.time.Clock()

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

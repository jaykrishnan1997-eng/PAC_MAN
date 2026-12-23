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
        pass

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

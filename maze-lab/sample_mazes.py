from mazegenerator import MazeGenerator
import json
from pathlib import Path

def show_maze(width: int, height: int, seed: int) -> None:
    """Generate and print a sample maze."""

    generator = MazeGenerator(
        size=(width, height),
        perfect=False,
        seed=seed
    )

    for row in generator.maze:
        print(" ".join(f"{cell:2}" for cell in row))

    folder = Path(__file__).parent / "generated"
    folder.mkdir(exist_ok=True)

    path = folder / f"maze-{width}x{height}-seed{seed}.json"

    data = {
        "width": width,
        "height": height,
        "seed": seed,
        "perfect": False,
        "grid": generator.maze,
    }

    path.write_text(
        json.dumps(data, indent=2) + "\n",
        encoding="utf-8"
    )

    print(f"Saved {path}")

if __name__ == "__main__":
    show_maze(14, 10, 42)
    show_maze(14, 10, 123)
    show_maze(16, 12, 42)
    show_maze(20, 15, 42)
    show_maze(18, 18, 42)
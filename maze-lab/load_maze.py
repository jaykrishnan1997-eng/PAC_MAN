import json
from pathlib import Path

def load_maze(filepath: Path) -> list[list[int]]:
    """Load the generated sample maze."""
    
    with open(filepath, "r") as file:
        data = json.load(file)

    grid: list[list[int]] = data["grid"]
    return grid

if __name__ == "__main__":
    folder = Path(__file__).parent / "generated"
    generated_maze = folder / "maze-14x10-seed42.json"

    maze = load_maze(generated_maze)

    for row in maze:
        print(" ".join(f"{cell:2}" for cell in row))

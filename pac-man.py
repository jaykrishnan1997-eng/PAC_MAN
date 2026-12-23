import sys
import json
from mazegenerator import MazeGenerator
from Engine.model import Config, Data, config_default


def _load_config(config_filepath: str = "config.json"):
    # Check, validate and load the config file
    if not config_filepath.endswith(".json"):
        print("Usage: python3 pac-man.py config.json")
        sys.exit(0)
    
    try:
        with open(config_filepath, 'r') as f:
            config_data = json.load(f)
    except Exception as e:
        print(f"Invalid config file: {e}")
        sys.exit(0)


    # setting default in case it doesnt exist
    if isinstance(config_data, dict):
            Data.configurations.append(Config(
                config_unit.get("highscore_filename", config_default["highscore_filename"]),
                config_unit.get("level", config_default["level"]),
                config_unit.get("lives", config_default["level"]),
                config_unit.get("pacgum", config_default["pacgum"]),
                config_unit.get("points_per_pacgum", config_default["points_per_pacgum"]),
                config_unit.get("points_per_super_pacgum", config_default["points_per_super_pacgum"]),
                config_unit.get("points_per_ghost", config_default["points_per_ghost"]),
                config_unit.get("seed", config_default["seed"]),
                config_unit.get("level_max_time", config_default["level_max_time"]))
            )

    elif isinstance(config_data, list):
        for config_unit in config_data:
            Data.configurations.append(Config(
                config_unit.get("highscore_filename", config_default["highscore_filename"]),
                config_unit.get("level", config_default["level"]),
                config_unit.get("lives", config_default["level"]),
                config_unit.get("pacgum", config_default["pacgum"]),
                config_unit.get("points_per_pacgum", config_default["points_per_pacgum"]),
                config_unit.get("points_per_super_pacgum", config_default["points_per_super_pacgum"]),
                config_unit.get("points_per_ghost", config_default["points_per_ghost"]),
                config_unit.get("seed", config_default["seed"]),
                config_unit.get("level_max_time", config_default["level_max_time"]))
            )

    else:
        print("Invalid configuration file")

def run(configs):
    generator = MazeGenerator(
        size=(15, 15),
        perfect=False,
        seed=42
    )
    print("Maze:")
    for row in generator.maze:
        print(row)
    print("Entry:", generator.maze_entry)
    print("Exit:", generator.maze_exit)
    print("Shortest path:", generator.shortest_path)


if __name__ == "__main__":

    # length of arguments must be 3
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        sys.exit(0)

    # Validate and create config object
    # breakpoint()
    config = _load_config(sys.argv[1])
    # Run
    run(config)

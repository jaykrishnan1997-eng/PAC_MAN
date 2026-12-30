import sys
import json
import time
import random
from Engine.beings import Ghosts, Pacman, Gums
from mazegenerator import MazeGenerator
from Engine.model import Config, Data, config_default
from Engine.utils import verify_coherence

from src.game_session import GameSession
from src.ui.window import Visualizer


def _load_config(data, config_filepath: str = "config.json"):
    # Check, validate and load the config file
    if not config_filepath.endswith(".json"):
        print("Usage: python3 pac-man.py config.json")
        sys.exit(1)

    # Read JSON file
    try:
        with open(config_filepath, 'r') as f:
            config_data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Invalid config file: {e}")
        sys.exit(1)

    # setting default in case config is not a dictionary
    if not isinstance(config_data, dict):
        print("Invalid config format. Using default configuration")
        config_data = {}

    #  Load config with default
    data.configuration = Config(
        config_data.get("highscore_filename", config_default["highscore_filename"]),
        config_data.get("level", config_default["level"]),
        config_data.get("lives", config_default["lives"]),
        config_data.get("pacgum", config_default["pacgum"]),
        config_data.get("points_per_pacgum", config_default["points_per_pacgum"]),
        config_data.get("points_per_super_pacgum", config_default["points_per_super_pacgum"]),
        config_data.get("points_per_ghost", config_default["points_per_ghost"]),
        config_data.get("seed", config_default["seed"]),
        config_data.get("level_max_time", config_default["level_max_time"])
    )

    return data.configuration


def _data_initiate(data):
    """ Initiate data from level 1 """
    data.current_level = 1
    return _load_level(data)


def _data_update(data: Data, key: int | None = None) -> None:
    """Process a player input or a scheduled ghost move."""
    
    # a timer that will reduce life and restart level if reached
    elapsed = time.monotonic() - data.level_start_time
    remaining_time = max(
        0,
        data.configuration.level_max_time - int(elapsed)
    )

    if remaining_time <= 0:
        data.configuration.lives -= 1

        if data.configuration.lives <= 0:
            data.game_status = "game_over"
            return

        _load_level(data)
        return

    if key is not None:
            data.pac_man.move(key)

    collected_gum = data.gums.collect()
    if collected_gum and not data.gums.gums:
        _next_level(data)
        return

    data.ghosts.update_cooldown()
    
    if key is None:
        data.ghosts.move()
    
    data.ghosts.check_collision()

    if data.configuration.lives <= 0:
        data.game_status = "game_over"


def _next_level(data):
    data.current_level += 1
    return _load_level(data)


def _load_level(data):
    """ Generate and initialize the current level """

    level_index = data.current_level - 1

    if not 0 <= level_index < len(data.configuration.level):
        data.game_status = "won"
        return data

    if data.current_level == 1:
        seed = 42
    else:
        seed = random.randint(0, 2**32 - 1)

    data.seed = seed

    generator = MazeGenerator(
        size=data.configuration.level[level_index],
        perfect=False,
        seed=seed
    )

    data.map = generator.maze
    verify_coherence(data.map)

    data.pac_man = Pacman(data)
    data.ghosts = Ghosts(data)
    data.gums = Gums(data)

    data.level_start_time = time.monotonic()

    return data


# def run(config_filepath):

#     # initializing the entire core
#     data: Data = Data()

#     # Load configuration
#     _load_config(data, config_filepath)

#     # Populate and instantiate data for a start
#     data.game_status = "playing"
#     data = _data_initiate(data)

#     while (
#         data.configuration.lives > 0
#         and data.game_status == "playing"
#     ):
#         _data_update(data)
#         # frame rate should coontrol this
#         time.sleep(1)
#         print(
#             "Pacman:", data.pac_man.current_position,
#             "Ghosts:", [g.current_position for g in data.ghosts.ghosts]
#         )
#     if data.configuration.lives <= 0:
#         data.game_status = "game_over"

def run(config_filepath: str) -> None:
    """Initialize the game engine and launch the graphical interface."""
    data = Data()

    _load_config(data, config_filepath)

    data.game_status = "playing"
    data = _data_initiate(data)

    session = GameSession(data, _data_update)

    visualizer = Visualizer()
    visualizer.run(session)

if __name__ == "__main__":

    # length of arguments must be 3
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        sys.exit(1)

    # Run
    run(sys.argv[1])

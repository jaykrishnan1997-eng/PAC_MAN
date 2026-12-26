import sys
import json
from Engine.beings import Ghosts, Pacman
from mazegenerator import MazeGenerator
from Engine.model import Config, Data, config_default
from Engine.utils import verify_coherence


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

    else:
        print("Invalid configuration file")

def _normalize_map(map):
    """ Validate and Open corners of the map and the central coridor """

    # validate the map
    verify_coherence(map)

    # Opening corners of map
    w = len(map[0])
    h = len(map)

    # top left
    map[0][0] = map[0][0] & ~2 
    map[0][0] = map[0][0] & ~4

    # top right 
    map[0][w - 1] = map[0][w - 1] & ~4 
    map[0][w - 1] = map[0][w - 1] & ~8

    # bottom left
    map[h - 1][0] = map[h - 1][0] & ~1 
    map[h - 1][0] = map[h - 1][0] & ~2

    # bottom right
    map[h - 1][w - 1] = map[h - 1][w - 1] & ~1 
    map[h - 1][w - 1] = map[h - 1][w - 1] & ~8

    return map



def _data_initiate(data):
    """ Initiate data from level 1 """
    
    generator = MazeGenerator(
        size=data.configuration.level[0],
        perfect=False,
        seed=42
    )
    data.map = _normalize_map(generator.maze)
    data.pac_man = Pacman(data)
    data.ghosts = Ghost(data)
    data.gums = Gums(data)

def _next_level(data):


def _data_update(data):
    

def run(config_filepath):

    # Load configuration
    config = _load_config(config_filepath)

    # Populate and instantiate data for a start
    data: Data = Data()
    data.configuration = coonfig
    data = _data_initiate(data)

    while (data.configuration.lives > 0):
        _data_update(data)

if __name__ == "__main__":

    # length of arguments must be 3
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        sys.exit(0)

    # Run
    run(sys.argv[1])

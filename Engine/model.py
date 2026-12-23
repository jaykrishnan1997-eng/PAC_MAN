
config_default = {
    "highscore_filename" : "score_file.json",
    "level": [
        {"width": 14, "height": 10},
        {"width": 14, "height": 12}
    ],
    "lives": 3,
    "pacgum": 42,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "seed": 42,
    "level_max_time": 90,
}


class Config:
    def __init__(
        self,
        highscore_filename,
        level,
        lives,
        pacgum,
        points_per_pacgum,
        points_per_super_pacgum,
        points_per_ghost,
        seed,
        level_max_time
    ):
        """A single configuration object, with self validation.
            Args:   highscore_filename,
                    level,
                    lives,
                    pacgum,
                    points_per_pacgum,
                    points_per_super_pacgum,
                    points_per_ghost,
                    seed,
                    level_max_time
            Return: Config object"""
        self.highscore_filename: str = highscore_filename
        self.level: list(dict, dict) = level
        self.lives: int = lives
        self.pacgum: int = pacgum
        self.points_per_pacgum: int = points_per_pacgum
        self.points_per_super_pacgum: int = points_per_super_pacgum
        self.points_per_ghost: int = points_per_ghost
        self.seed: int = seed
        self.level_max_time: int = level_max_time

        # config filename defaulting

        if not highscore_filename.endswith(".json"):
            self.highscore_filename = config_default["score_file"]

        # level defaulting
        # breakpoint()
        if (not isinstance(self.level, list)
            or (not all(isinstance(items, dict))
            or (key not in ["width", "height"] for key in items.keys() or
                value <= 0 for value in items.values())
                for items in self.level)
        ):
            self.level: list(dict, dict) = config_default["level"]

        breakpoint()
        # remaining numerical values validation
        arg_list = [self.lives, self.pacgum, self.points_per_pacgum, self.points_per_super_pacgum, self.points_per_ghost, self.seed, self.level_max_time]
        for index, arg in enumerate(arg_list):
            if arg < 1:
                arg = config_default.values[f"{index} + 2"]


class Data:
    """ Data(Stat) is the class that contain every releveant object of the game"""    
    game_status: str = "Alive"
    current_level: int = 1
    configurations: list[Config] = []
    current_score: int = 0
    cheat_mode: str | None = None
    pac_man: Pacman = None
    ghosts: list[Ghosts] = []
    gums: list[Gums] = []
    map: Map = None


class Log:
    log_data: list[str] = []
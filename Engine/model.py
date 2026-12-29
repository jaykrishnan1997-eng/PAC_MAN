
config_default = {
    "highscore_filename": "score_file.json",
    "level": [[15, 15] for i in range(10)],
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
        self.level: list[list[int]] = level
        self.lives: int = lives
        self.pacgum: int = pacgum
        self.points_per_pacgum: int = points_per_pacgum
        self.points_per_super_pacgum: int = points_per_super_pacgum
        self.points_per_ghost: int = points_per_ghost
        self.seed: int = seed
        self.level_max_time: int = level_max_time

        # config filename defaulting

        if not highscore_filename.endswith(".json"):
            self.highscore_filename = config_default["highscore_filename"]

        # level defaulting

        if self.level != config_default["level"]:
            if isinstance(self.level, list):
                temp_list = []
                for arr in self.level:
                    if (
                        isinstance(arr, dict)
                        and "width" in arr.keys()
                        and "height" in arr.keys()
                        and isinstance(arr["width"], int)
                        and not isinstance(arr["width"], bool)
                        and isinstance(arr["height"], int)
                        and not isinstance(arr["height"], bool)
                    ):
                        temp_list.append([arr["width"], arr["height"]])
                    else:
                        temp_list.append([15, 15])

                if len(temp_list) < 10:
                    for _ in range(10 - len(temp_list)):
                        temp_list.append([15, 15])

                self.level = temp_list
            else:
                self.level = config_default["level"].copy()
        else:
            self.level = config_default["level"].copy()

        # remaining numerical values validation
        arg_list = [
            self.lives,
            self.pacgum,
            self.points_per_pacgum,
            self.points_per_super_pacgum,
            self.points_per_ghost,
            self.seed,
            self.level_max_time
        ]
        for index, arg in enumerate(arg_list):
            if arg < 1:
                if index == 0:
                    self.lives = config_default["lives"]
                elif index == 1:
                    self.pacgum = config_default["pacgum"]
                elif index == 2:
                    self.points_per_pacgum = config_default["points_per_pacgum"]
                elif index == 3:
                    self.points_per_super_pacgum = config_default["points_per_super_pacgum"]
                elif index == 4:
                    self.points_per_ghost = config_default["points_per_ghost"]
                elif index == 5:
                    self.seed = config_default["seed"]
                elif index == 6:
                    self.level_max_time = config_default["level_max_time"]


class Data:
    """ Data(Stat) is the class that contain every releveant object of the game"""
    def __init__(self):
        # Alive, Dead or Won
        # game_status: str = "Alive"
        self.current_level: int = 1
        self.level_start_time = None
        self.configuration: Config = None
        self.current_score: int = 0
        self.cheat_mode: str | None = None
        self.pac_man = None
        self.ghosts = []
        self.gums = []
        self.map = None


class Log:
    log_data: list[str] = []

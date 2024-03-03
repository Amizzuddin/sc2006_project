import traceback
from dataclasses import asdict

if __name__ == "__main__":
    import sys
    from os.path import dirname, realpath, join
    import logging

    file_dir = dirname(realpath(__file__))
    file_dir = join(file_dir, "../../..")
    sys.path.insert(0, file_dir)

from Workspace.logger import logger


# NOTE: functions of class has to be async
class DataService:
    def __init__(self) -> None:
        pass

    def execute(self) -> None:
        pass

    def get_weather_forecast() -> weatherInfo:
        asdict()
        pass


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting DataService Unit Test")

    dataService = DataService()

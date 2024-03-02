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
        self.dataset_urls: list[str] = [
            "d_ea9ed51da2787afaf8e51f827c304208",  # Jan,2015 to Dec,2016 last_link: &offset=37100
            # "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",  # Jan,2017 onwards
        ]
        logger.debug(self.dataset_urls)

    def execute(self) -> None:
        pass

    def get_weather_forecast() -> weatherInfo:
        asdict()
        pass


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting DataService Unit Test")

    dataService = DataService()

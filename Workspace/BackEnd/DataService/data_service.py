from pathlib import Path
from typing import Optional

from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler

# import traceback
# from Workspace.logger import logger
# from dataclasses import asdict


# NOTE: functions of class has to be async
class DataService:
    def __init__(self, dataset_directory: Optional[Path] = None) -> None:
        self.dataset_handler = DatasetHandler(dataset_directory)
        self.weather_handler = WeatherHandler()

    def setup(self) -> None:
        self.dataset_handler.validate_storage()

    # def get_weather_forecast(locati) -> weatherInfo:
    #     pass

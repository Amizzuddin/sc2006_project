"""
@File    :   ~/sc2006_project/Workspace/BackEnd/backend.py
@Time    :   2024/04/07 21:53:11
@Author  :   Amizzuddin Amin Chan
@Desc    :   An interface for FrontEnd to all backend data handling
"""

from pathlib import Path
from typing import Optional

from pandas import DataFrame

from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler

# from Workspace.BackEnd.AnalysisService.analysis_handler import AnalysisHandler

# import traceback
# from Workspace.logger import logger
# from dataclasses import asdict


# NOTE: functions of class has to be async
class BackendService:
    def __init__(self, dataset_directory: Optional[Path] = None) -> None:
        self.dataset_handler = DatasetHandler(dataset_directory)
        self.weather_handler = WeatherHandler()

    def setup(self) -> None:
        self.dataset_handler.validate_storage()

    def get_dataframe(self) -> DataFrame:
        return self.dataset_handler.get_dataframe()

    # def get_weather_forecast(locati) -> weatherInfo:
    #     pass

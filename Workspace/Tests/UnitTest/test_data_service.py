#!/usr/bin/env python3
from inspect import stack

from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler
from Workspace.data_type import locationType
from Workspace.logger import logger
from Workspace.Tests.UnitTest.conftest import log_test_name


def test_validate_storage(mock_dataset_handler: DatasetHandler) -> None:
    log_test_name(function_name=stack()[0].function)
    mock_dataset_handler.validate_storage()


def test_get_weather_info(
    mock_weather_handler: WeatherHandler, mock_locations: list[locationType]
) -> None:
    log_test_name(function_name=stack()[0].function)

    for mock_location in mock_locations:
        weather_info = mock_weather_handler.get_weather_info(mock_location)
        logger.debug(weather_info)

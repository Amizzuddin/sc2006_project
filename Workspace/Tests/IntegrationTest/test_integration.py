#!/usr/bin/env python3
"""
@File    :   ~/sc2006_project/Workspace/Tests/test_backend_service.py
@Time    :   2024/04/07 22:05:10
@Author  :   Amizzuddin Amin Chan
@Desc    :   Integration test for application
"""

# from pathlib import Path

from flask import Flask
from flask.testing import FlaskClient
from pytest import fixture

from Workspace.BackEnd.AnalysisService.analysis_handler import AnalysisHandler
from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler

# from Workspace.data_type import flatType, locationType, predictPriceParameters
from Workspace.FrontEnd.user_interface_handler import app
from Workspace.logger import logger


@fixture
def mock_user_interface_handler() -> Flask:
    yield app


@fixture
def mock_user_interface_client(mock_user_interface_handler: Flask) -> FlaskClient:
    return mock_user_interface_handler.test_client()


@fixture
def mock_browse_page_post() -> dict[str, str]:
    return {
        "flat_type": "1 ROOM",
        "town": "ANG MO KIO",
        "storey_range": "1",
        "remaining_lease": "1",
        "floor_area_sqm": "31",
    }


@fixture
def mock_dataset_handler() -> DatasetHandler:
    # storage_directory = Path("Workspace/BackEnd/DataService/storage")
    # return DatasetHandler(storage_directory)
    return DatasetHandler()


@fixture
def mock_analysis_handler() -> AnalysisHandler:
    # storage_directory = Path("Workspace/BackEnd/AnalysisService/storage")
    # return AnalysisHandler(storage_directory)
    return AnalysisHandler()


@fixture
def mock_weather_handler() -> WeatherHandler:
    return WeatherHandler()


def test_integration(
    mock_user_interface_client: FlaskClient, mock_browse_page_post: dict[str, str]
) -> None:
    logger.debug("Execute Integration Test")
    mock_user_interface_client.post("/browse", data=mock_browse_page_post)

from os.path import dirname, realpath
from pathlib import Path

from flask import Flask
from flask.testing import FlaskClient
from pytest import fixture

from Workspace.BackEnd.AnalysisService.analysis_handler import AnalysisHandler
from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler
from Workspace.data_type import flatType, locationType, predictPriceParameters
from Workspace.FrontEnd.user_interface_handler import app
from Workspace.logger import logger

current_file_dir = dirname(realpath(__file__))


@fixture
def mock_dataset_handler() -> DatasetHandler:
    storage_directory = Path(f"{current_file_dir}/storage")
    return DatasetHandler(storage_directory)


@fixture
def mock_analysis_handler() -> AnalysisHandler:
    storage_directory = Path(f"{current_file_dir}/storage")
    return AnalysisHandler(storage_directory)


@fixture
def mock_weather_handler() -> WeatherHandler:
    return WeatherHandler()


def log_test_name(function_name: str) -> None:
    logger.info(f"Commencing {function_name.upper()} test")


@fixture
def mock_predict_price_parameters() -> predictPriceParameters:
    mock_location = locationType.BEDOK
    mock_location_code = mock_location.to_enum_code()

    mock_flat_type = flatType.FIVE_ROOM
    mock_flat_type_code = mock_flat_type.to_enum_code()

    return predictPriceParameters(
        town=mock_location_code,
        flat_type=mock_flat_type_code,
        storey_range=5,
        floor_area_sqm=60,
        remaining_lease=50,
    )


@fixture
def mock_locations() -> list[locationType]:
    mock_locations = [
        locationType.BEDOK,
        locationType.CENTRAL_AREA,
        locationType.KALLANG_WHAMPOA,
    ]
    return mock_locations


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

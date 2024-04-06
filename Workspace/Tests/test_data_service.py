#!/usr/bin/env python3
from os.path import dirname, realpath
from pathlib import Path

from pytest import fixture

from Workspace.BackEnd.DataService.data_service import DataService

# from Workspace.common import logger


current_file_dir = dirname(realpath(__file__))


@fixture
def mock_data_service() -> DataService:
    storage_directory = Path(f"{current_file_dir}/storage")
    return DataService(storage_directory)


def test_setup(mock_data_service: DataService) -> None:
    mock_data_service.setup()


# logger.setLevel(logging.DEBUG)
#     logger.info("Starting Dataset Handler Unit Test")

#     datasetHandler = DatasetHandler()
#     datasetHandler.get_dataframe()

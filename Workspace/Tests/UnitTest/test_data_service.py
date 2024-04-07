#!/usr/bin/env python3

from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler

# from Workspace.common import logger


def test_setup(mock_dataset_handler: DatasetHandler) -> None:
    mock_dataset_handler.validate_storage()


# logger.setLevel(logging.DEBUG)
#     logger.info("Starting Dataset Handler Unit Test")

#     datasetHandler = DatasetHandler()
#     datasetHandler.get_dataframe()

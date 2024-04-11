#!/usr/bin/env python3
"""
@File    :   ~/sc2006_project/Workspace/Tests/test_analysis_service.py
@Time    :   2024/04/07 22:02:58
@Author  :   Amizzuddin Amin Chan
@Desc    :   Unittest for Analysis Handler
"""
from inspect import stack

from Workspace.BackEnd.AnalysisService.analysis_handler import AnalysisHandler
from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.data_type import predictPriceParameters
from Workspace.logger import logger
from Workspace.Tests.UnitTest.conftest import log_test_name

# from pytest import LogCaptureFixture, fixture


def test_train(
    mock_analysis_handler: AnalysisHandler, mock_dataset_handler: DatasetHandler
) -> None:
    log_test_name(function_name=stack()[0].function)
    mock_dataset_handler.validate_manifest_and_dataset_with_source()
    mock_dataframe = mock_dataset_handler.get_dataframe()
    logger.debug(mock_dataframe)
    mock_analysis_handler.train(mock_dataframe)


def test_prediction(
    mock_predict_price_parameters: predictPriceParameters,
    mock_analysis_handler: AnalysisHandler,
) -> None:
    log_test_name(function_name=stack()[0].function)
    logger.debug(mock_predict_price_parameters)
    result = mock_analysis_handler.predictPrice(
        parameters=mock_predict_price_parameters
    )
    logger.debug(result)

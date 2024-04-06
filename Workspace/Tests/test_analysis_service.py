#!/usr/bin/env python3
from pytest import fixture

from Workspace.BackEnd.AnalysisService.analysis_service import AnalysisService
from Workspace.common import logger
from Workspace.data_type import flatType, locationType, predictPriceParameters

# from pytest import LogCaptureFixture, fixture


@fixture
def mock_predict_price_parameters() -> predictPriceParameters:
    location = locationType.BEDOK
    location_code = location.to_enum_code()
    logger.debug(location_code)
    flat_type = flatType.FIVE_ROOM
    flat_type_code = flat_type.to_enum_code()
    logger.debug(flat_type_code)
    return predictPriceParameters(
        location_type_code=location_code,
        flat_type_code=flat_type_code,
        storey_range=5,
        floor_area_sqm=60,
        remaining_lease=50,
    )


# @fixture
# def mock_


@fixture
def mock_analysis_service() -> AnalysisService:
    return AnalysisService()


def test_prediction(
    mock_predict_price_parameters: predictPriceParameters,
    mock_analysis_service: AnalysisService,
) -> None:

    logger.debug(mock_predict_price_parameters)

    result = mock_analysis_service.predictPrice(
        parameters=mock_predict_price_parameters
    )
    logger.debug(result)

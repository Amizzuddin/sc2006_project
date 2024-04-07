"""
@File    :   ~/sc2006_project/Workspace/BackEnd/data_type.py
@Time    :   2024/04/07 21:36:16
@Author  :   Amizzuddin Amin Chan
@Desc    :   Common data types shared among DataService and AnalysisService
"""

from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import NewType

from dataclass_csv import dateformat

from Workspace.data_type import locationType

locationTypeCode = NewType("locationTypeCode", int)
flatTypeCode = NewType("flatTypeCode", int)
remainingLease = NewType("remainingLease", int)
locationName = NewType("locationName", str)

storeyRange = NewType("storeyRange", int)
WeatherForecast = NewType("WeatherForecast", str)


##### Dataset Data #####
class recordsTypeLabels(Enum):
    MONTH: str = "month"
    TOWN: str = "town"
    FLAT_TYPE: str = "flat_type"
    BLOCK: str = "block"
    STREET_NAME: str = "street_name"
    STOREY_RANGE: str = "storey_range"
    FLOOR_AREA_SQM: str = "floor_area_sqm"
    FLAT_MODEL: str = "flat_model"
    LEASE_COMMENCE_DATE: str = "lease_commence_date"
    REMAINING_LEASE: str = "remaining_lease"
    RESALE_PRICE: str = "resale_price"
    ID: str = "_id"


@dateformat("%Y-%m-%d")
@dataclass
class datasetType:
    month: date
    town: locationTypeCode  # locationType
    flat_type: flatTypeCode  # flatType
    block: str  # can be either numeric or alphanumberic
    street_name: str
    storey_range: storeyRange
    floor_area_sqm: float  # int # there seems to have 60.3
    flat_model: str
    lease_commence_date: int
    remaining_lease: remainingLease
    resale_price: float  # found one with float type


##### Weather Data #####
@dataclass
class locationWeatherInfo:
    area: locationType
    forecast: WeatherForecast  # str

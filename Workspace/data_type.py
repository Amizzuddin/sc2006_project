from dataclasses import dataclass
from enum import Enum
from datetime import date, datetime
from typing import NewType
from re import findall

import sys
from os.path import dirname, realpath, join

file_dir = dirname(realpath(__file__))
file_dir = join(file_dir, "../../..")
sys.path.insert(0, file_dir)
# from Workspace.common import get_int_from_str
# from Workspace.logger import logger

storeyRange = NewType("storeyRange", int)
remainingLease = NewType("remainingLease", int)
locationTypeCode = NewType("locationTypeCode", int)
flatTypeCode = NewType("flatTypeCode", int)


class locationType(Enum):
    ANG_MO_KIO: str = "ANG MO KIO"
    BEDOK: str = "BEDOK"
    BISHAN: str = "BISHAN"
    BUKIT_BATOK: str = "BUKIT BATOK"
    BUKIT_MERAH: str = "BUKIT MERAH"
    BUKIT_PANJANG: str = "BUKIT PANJANG"
    BUKIT_TIMAH: str = "BUKIT TIMAH"
    CENTRAL_AREA: str = "CENTRAL AREA"
    CHOA_CHU_KANG: str = "CHOA CHU KANG"
    CENTRAL_AREA: str = "CENTRAL AREA"
    CHOA_CHU_KANG: str = "CHOA CHU KANG"
    CLEMENTI: str = "CLEMENTI"
    GEYLANG: str = "GEYLANG"
    HOUGANG: str = "HOUGANG"
    JURONG_EAST: str = "JURONG EAST"
    JURONG_WEST: str = "JURONG WEST"
    KALLANG_WHAMPOA: str = "KALLANG/WHAMPOA"
    MARINE_PARADE: str = "MARINE PARADE"
    PASIR_RIS: str = "PASIR RIS"
    PUNGGOL: str = "PUNGGOL"
    QUEENSTOWN: str = "QUEENSTOWN"
    SEMBAWANG: str = "SEMBAWANG"
    SENGKANG: str = "SENGKANG"
    SERANGOON: str = "SERANGOON"
    TAMPINES: str = "TAMPINES"
    TOA_PAYOH: str = "TOA PAYOH"
    WOODLANDS: str = "WOODLANDS"
    YISHUN: str = "YISHUN"


class flatType(Enum):
    ONE_ROOM: str = "1 ROOM"
    TWO_ROOM: str = "2 ROOM"
    THREE_ROOM: str = "3 ROOM"
    FOUR_ROOM: str = "4 ROOM"
    FIVE_ROOM: str = "5 ROOM"
    EXECUTIVE: str = "EXECUTIVE"
    MULTI_GENERATION: str = "MULTI-GENERATION"
    MULTI_GENERATION: str = "MULTI-GENERATION"


@dataclass
class predictPriceParameters:  # UML states as inputParameters
    location_type: locationType
    flat_type: flatType
    storey_range: str
    floor_area_sqm: int
    lease_commence_date: int


def get_int_from_str(data: str) -> list[int]:

    return_list: list[int] = list()

    if not isinstance(data, str):
        logger.error(f"Invalid type: {type(data)}")
        return return_list

    return [int(number_string) for number_string in findall(r"\b\d+\b", data)]


@dataclass
class storeyRange:
    description: str
    category: int  # when category == 0  it is undefined

    def __init__(self, storey_range: str) -> None:
        self.description = storey_range

        storey_range_int = get_int_from_str(storey_range)
        if len(storey_range_int) != 2:
            logger.error(f"Invalid storey_range: {storey_range_int}")
            self.category = 0
            return
        self.category = int(sum(storey_range_int) / 6) + 1


@dataclass
class remainingLease:
    months: int  # when months == 0  it is undefined

    def __init__(self, remaining_lease: str) -> None:
        years_months_int = get_int_from_str(remaining_lease)
        # logger.debug(years_months_int)

        if len(years_months_int) < 1 or len(years_months_int) > 2:
            logger.error(f"Invalid remaining_lease: {years_months_int}")
            self.months = 0
            return
        self.months = years_months_int[0] * 12 + (0 if len(years_months_int) == 1 else years_months_int[1])

    def get_years(self) -> int:
        return int(self.months / 12)


@dataclass
class datasetType:
    month: datetime
    town: locationTypeCode  # locationType
    flat_type: flatTypeCode  # flatType
    block: str  # can be either numeric or alphanumberic
    street_name: str
    storey_range: storeyRange
    floor_area_sqm: float  # int # there seems to have 60.3
    floor_area_sqm: float  # int # there seems to have 60.3
    flat_model: str
    lease_commence_date: int
    remaining_lease: remainingLease
    resale_price: float  # found one with float type


@dataclass
class measureType:
    high: float
    low: float


@dataclass
class windInfo:
    speed: measureType
    direction: str


@dataclass
class segmentWeatherInfo:  # UML states as weatherType
    forecast: str
    relative_humidity: measureType
    temperature: measureType
    wind: windInfo


@dataclass
class validType:
    start: date
    end: date


@dataclass
class weatherInfo:
    update_timestamp: date
    timestamp: date
    valid_period: validType
    general: list[segmentWeatherInfo]

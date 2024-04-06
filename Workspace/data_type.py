from dataclasses import dataclass
from datetime import date, datetime
from enum import Enum
from typing import NewType

from dataclass_csv import dateformat

storeyRange = NewType("storeyRange", int)
remainingLease = NewType("remainingLease", int)
locationTypeCode = NewType("locationTypeCode", int)
flatTypeCode = NewType("flatTypeCode", int)
locationName = NewType("locationName", str)

EnumMemberCode = NewType("EnumMemberCode", int)


class GenericEnumBase(Enum):

    @classmethod
    def from_enum_code(cls, enum_member_index: int) -> "GenericEnumBase":
        from Workspace.common import logger

        logger.debug(f"{enum_member_index}, {type(enum_member_index)}")

        if (enum_member_index <= 0) or (enum_member_index > len(cls)):
            raise RuntimeError(
                f"[OUT-OF-RANGE] Invalid enum index: {enum_member_index}."
            )

        index_enum_members = list(cls)
        return index_enum_members[enum_member_index - 1]

    def to_enum_code(self) -> EnumMemberCode:
        from Workspace.common import logger

        for index, enum_member in enumerate(type(self), start=1):
            logger.debug(f"[{self}] {index}: {enum_member}")
            if self is enum_member:
                return EnumMemberCode(index)

        raise RuntimeError(f"Unable to retrieve code for {self}")


class locationType(GenericEnumBase):
    ANG_MO_KIO: str = "ANG MO KIO"
    BEDOK: str = "BEDOK"
    BISHAN: str = "BISHAN"
    BUKIT_BATOK: str = "BUKIT BATOK"
    BUKIT_MERAH: str = "BUKIT MERAH"
    BUKIT_PANJANG: str = "BUKIT PANJANG"
    BUKIT_TIMAH: str = "BUKIT TIMAH"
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


class flatType(GenericEnumBase):
    ONE_ROOM: str = "1 ROOM"
    TWO_ROOM: str = "2 ROOM"
    THREE_ROOM: str = "3 ROOM"
    FOUR_ROOM: str = "4 ROOM"
    FIVE_ROOM: str = "5 ROOM"
    EXECUTIVE: str = "EXECUTIVE"
    MULTI_GENERATION: str = "MULTI-GENERATION"


@dataclass
class predictPriceParameters:  # UML states as inputParameters
    location_type_code: EnumMemberCode
    flat_type_code: EnumMemberCode
    storey_range: int
    floor_area_sqm: int
    remaining_lease: int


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


@dataclass
class locationWeatherInfo:
    area: locationType
    forecast: str


@dataclass
class validType:
    start: datetime
    end: datetime


@dataclass
class weatherInfo:
    update_timestamp: datetime
    timestamp: datetime
    valid_period: validType
    forecasts: list[locationWeatherInfo]

from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import date


class datasetFeatures(Enum):
    MONTH: str = "month"
    TOWN: str = "town"
    FLAT_TYPE: str = "flat_type"
    BLOCK: str = "block"
    STREET_NAME: str = "street_name"
    FLOOR_AREA_SQM: str = "floor_area_sqm"
    FLAT_MODEL: str = "flat_model"
    LEASE_COMMENCE_DATE: str = "lease_commence_date"
    REMAINING_LEASE: str = "remaining_lease"
    RESALE_PRICE: str = "resale_price"


class locationType(Enum):
    ANG_MO_KIO: str = "ANG MO KIO"
    BEDOK: str = "BEDOK"
    BISHAN: str = "BISHAN"
    BUKIT_BATOK: str = "BUKIT BATOK"
    BUKIT_MERAH: str = "BUKIT MERAH"
    BUKIT_PANJANG: str = "BUKIT PANJANG"
    BUKIT_TIMAH: str = "BUKIT TIMAH"
    CENTRAL_AREA: str = "CENTRAL_AREA"
    CHOA_CHU_KANG: str = "CHOA_CHU_KANG"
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
    MULTI_GENERATION: str = "MULTI_GENERATION"


@dataclass
class predictPriceParameters:  # UML states as inputParameters
    town: locationType  # UML states as location_type
    flat_type: flatType
    storey_range: str
    floor_area_sqm: int
    lease_commence_date: int


@dataclass
class datasetType:  # requires to map this to Enum datasetFeatures (may not be required)
    month: date
    town: locationType
    flat_type: flatType
    block: int
    street_name: str
    storey_range: str
    floor_area_sqm: int
    flat_mode: str
    lease_commence_date: int
    remaining_lease: int
    resale_price: int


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

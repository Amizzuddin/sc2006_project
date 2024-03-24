from dataclasses import dataclass, field, asdict
from dataclasses_json import dataclass_json
from marshmallow import fields
from dateutil.relativedelta import relativedelta
from enum import Enum
from typing import Optional, Union, NewType
import datetime

# adding lines 5 to 9 so that able to import files from parent folder
import sys
from os.path import dirname, realpath, join

file_dir = dirname(realpath(__file__))
file_dir = join(file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.logger import logger
from Workspace.data_type import datasetType, weatherInfo, locationName

Filename = NewType("Filename", str)


class ResponseDataValidationResult(Enum):
    STOP = 0
    SKIP = 1
    START = 2
    CONTINUE = 3
    END = 4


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


@dataclass
class fieldsType:
    type: str  # determines the data type of the dataset column/label
    id: recordsTypeLabels


@dataclass
class recordsType(datasetType):
    _id: int


@dataclass
class datasetApiLinks:
    start: str
    next: str
    prev: Optional[str] = None


@dataclass
class resultType:
    resource_id: str
    fields: list[fieldsType]
    records: list[recordsType]
    _links: datasetApiLinks
    total: int
    offset: Optional[int] = None


@dataclass
class resalePriceResponse:
    help: str
    success: bool
    result: resultType


@dataclass_json
@dataclass
class manifestRangeType:
    date: datetime.date = field(
        metadata={
            "dataclasses_json": {
                # "encoder": datetime.datetime.isoformat,
                # "decoder": datetime.datetime.fromisoformat,
                "mm_field": datetime.date,
            }
        }
    )
    link: str = ""

    # def __init__(self, date: datetime.date, link: Optional[str] = None):
    #     self.date = date
    #     self.link = link if link is not None else ""

    def __eq__(self, comparand: "manifestRangeType") -> bool:
        comparor_dict = asdict(self)
        comparand_dict = asdict(comparand)
        for field in comparor_dict.keys():
            # logger.debug(f"{field} [{type(comparor_dict[field])}] = {isinstance(comparor_dict[field], datetime.date)}")

            if comparor_dict[field] != comparand_dict[field]:
                return False

        return True


@dataclass_json
@dataclass
class datasetManifest:
    start: manifestRangeType
    end: manifestRangeType
    file: Filename
    total: int  # indicates total dataset in the file

    def __init__(
        self,
        start: Union[datetime.date, manifestRangeType],
        end: Optional[datetime.date] = None,
        file: Optional[str] = None,
        total: Optional[int] = None,
    ):
        # logger.debug(type(start))
        self.start = manifestRangeType(date=start) if isinstance(start, datetime.date) else start
        self.end = end if end is not None else manifestRangeType(date=start + relativedelta(months=11))
        self.file = Filename(file if file is not None else f"{self.start.date.year}_dataset.csv")
        self.total = total if total is not None else 0

    def __eq__(self, comparand: "datasetManifest") -> bool:
        # logger.debug(f"{self} VS {comparand}")

        comparor_dict = asdict(self)
        comparand_dict = asdict(comparand)
        for field in comparor_dict.keys():
            if comparor_dict[field] != comparand_dict[field]:
                return False

        return True

    def is_valid_dataset(self) -> bool:

        fields_and_values = asdict(self)
        for field in fields_and_values.keys():
            attribute_value = getattr(self, field)
            # logger.debug(f"{field}: {attribute_value}")
            if attribute_value is None:
                return False

            elif isinstance(attribute_value, manifestRangeType) and (not attribute_value.link):
                return False

            elif isinstance(attribute_value, int) and (attribute_value == 0):
                return False

        return True


@dataclass
class locationCoordinates:
    longitude: float
    latitude: float


@dataclass
class areaMetadata:
    name: locationName
    label_location: locationCoordinates


@dataclass
class weatherInfoResponse:
    items: list[weatherInfo]
    api_info: dict[str, str]
    area_metadata: list[areaMetadata]

from dataclasses import dataclass, field
from dataclasses_json import dataclass_json
from dateutil.relativedelta import relativedelta
from enum import Enum
from typing import Optional
from datetime import datetime

# adding lines 5 to 9 so that able to import files from parent folder
import sys
from os.path import dirname, realpath, join

file_dir = dirname(realpath(__file__))
file_dir = join(file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.logger import logger
from Workspace.data_type import datasetType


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


@dataclass
class resalePriceResponse:
    help: str
    success: bool
    result: resultType


@dataclass_json
@dataclass
class manifestRangeType:
    date: datetime
    link: str = ""


@dataclass_json
@dataclass
class datasetManifest:
    # start: datetime
    # end: datetime
    # links: list[str] = field(default_factory= lambda: list)

    start: manifestRangeType
    end: manifestRangeType
    file: str
    total: int = 0  # indicates total dataset in the file

    def __init__(self, start: datetime):
        logger.debug(start)
        self.start = manifestRangeType(date=start)
        self.end = manifestRangeType(date=start + relativedelta(months=11))
        self.file = f"{self.start.date.year}_dataset.csv"

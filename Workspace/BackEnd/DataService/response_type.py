from dataclasses import dataclass
from enum import Enum

# adding lines 5 to 9 so that able to import files from parent folder
import sys
from os.path import dirname, realpath, join

file_dir = dirname(realpath(__file__))
file_dir = join(file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.data_type import datasetType


class resalePriceFeatures(Enum):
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


@dataclass
class fieldsType:
    type: str
    id: str  # resalePriceFeatures


@dataclass
class recordsType(datasetType):
    _id: int  # = field_from_dict()


@dataclass
class resultType:
    resource_id: str
    total: int
    fields: list[fieldsType]
    records: list[recordsType]
    _links: dict[str, str]


@dataclass
class resalePriceResponse:
    help: str
    success: bool
    result: resultType  # = field_from_dict()

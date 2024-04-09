"""
@File    :   ~/sc2006_project/Workspace/BackEnd/DataService/data_type.py
@Time    :   2024/04/07 21:37:16
@Author  :   Amizzuddin Amin Chan
@Desc    :   Data types shared among DataService handlers
"""

import datetime
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import NewType, Optional, Union

from dataclasses_json import dataclass_json
from dateutil.relativedelta import relativedelta
from yamldataclassconfig import YamlDataClassConfig

from Workspace.BackEnd.data_type import datasetType, recordsTypeLabels
from Workspace.data_type import locationWeatherInfo, locationWeatherType

Filename = NewType("Filename", str)


class ResponseDataValidationResult(Enum):
    STOP = 0
    SKIP = 1
    START = 2
    CONTINUE = 3
    END = 4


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
        metadata={"dataclasses_json": {"mm_field": datetime.date}}
    )
    link: str = ""

    # def __eq__(self, comparand: "manifestRangeType") -> bool:
    #     comparor_dict = asdict(self)
    #     comparand_dict = asdict(comparand)
    #     # for field in comparor_dict.keys():

    #     #     if comparor_dict[field] != comparand_dict[field]:
    #     #         return False

    #     # return True
    #     return all(comparor_dict[key] == comparand_dict[key] for key in comparor_dict.keys())


@dataclass_json
@dataclass
class datasetManifest:
    start: manifestRangeType
    end: manifestRangeType
    file: Filename = field(metadata={"dataclasses_json": {"mm_field": Filename}})
    total: int  # indicates total dataset in the file

    def __init__(
        self,
        start: Union[datetime.date, manifestRangeType],
        end: Optional[Union[datetime.date, manifestRangeType]] = None,
        file: Optional[str] = None,
        total: Optional[int] = None,
    ):

        self.start = (
            manifestRangeType(date=start) if isinstance(start, datetime.date) else start
        )

        if end is None:
            self.end = manifestRangeType(
                date=self.start.date + relativedelta(months=11)
            )
        else:
            if isinstance(end, manifestRangeType):
                self.end = end
            else:
                self.end = manifestRangeType(date=end)
        self.file = Filename(
            file if file is not None else f"{self.start.date.year}_dataset.csv"
        )
        self.total = total if total is not None else 0

    # def __eq__(self, comparand: "datasetManifest") -> bool:
    #     comparor_dict = asdict(self)
    #     comparand_dict = asdict(comparand)
    #     # for field in comparor_dict.keys():
    #     #     if comparor_dict[field] != comparand_dict[field]:
    #     #         return False

    #     # return True
    #     return all(comparor_dict[key] == comparand_dict[key] for key in comparor_dict.keys())

    def is_complete_manifest(self) -> bool:

        fields_and_values = asdict(self)
        for key in fields_and_values.keys():
            attribute_value = getattr(self, key)
            if attribute_value is None:
                return False

            if isinstance(attribute_value, manifestRangeType) and (
                not attribute_value.link
            ):
                return False

            if isinstance(attribute_value, int) and (attribute_value == 0):
                return False

        return True


# NOTE: Manifest data format
@dataclass_json
@dataclass
class manifestConfig(YamlDataClassConfig):  # type: ignore
    manifest: list[datasetManifest] = field(default_factory=lambda: [])


@dataclass
class validType:
    start: datetime.datetime
    end: datetime.datetime


@dataclass
class weatherInfo:
    update_timestamp: datetime.datetime
    timestamp: datetime.datetime
    valid_period: validType
    forecasts: list[locationWeatherInfo]


@dataclass
class locationCoordinates:
    longitude: float
    latitude: float


@dataclass
class areaMetadata:
    name: locationWeatherType
    label_location: locationCoordinates


@dataclass
class weatherInfoResponse:
    items: list[weatherInfo]
    api_info: dict[str, str]
    area_metadata: list[areaMetadata]

import traceback
import requests
from requests.exceptions import RequestException, HTTPError, Timeout
import json
from dataclasses import dataclass, make_dataclass, fields
from enum import Enum

if __name__ == "__main__":
    import sys
    from os.path import dirname, realpath, join
    import logging

    file_dir = dirname(realpath(__file__))
    file_dir = join(file_dir, "../../..")
    sys.path.insert(0, file_dir)

from Workspace.logger import logger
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
    _id: str


@dataclass
class resultType:
    resource_id: str
    fields: list[fieldsType]
    records: list[recordsType]
    _links: dict[str, str]
    total: int


@dataclass
class resalePriceResponse:
    help: str
    success: bool
    result: resultType


# class InterfaceService:
#     def __init__(self) -> None:
#         pass

#     def get

if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting DataService Unit Test")
    # logger.debug(get_type_hints(recordsType))
    api_url = "https://data.gov.sg/api/action/datastore_search?resource_id=d_8b84c4ee58e3cfc0ece0d773c8ca6abc"

    try:
        response = requests.get(api_url)
        logger.debug(response)

        if response.status_code != 200:
            raise HTTPError(response)

        data = response.json()
        logger.debug(type(data))
        # logger.debug(data)
        logger.debug(data.keys())
        logger.debug(data["result"].keys())
        # logger.debug(type(data["result"]["fields"]))
        # logger.debug(type(data["result"]["records"]))
        # logger.debug(type(data["result"]["_links"]))

        data_new = resalePriceResponse(**data)
        logger.debug(type(data_new))
        # logger.debug(data_new)

        logger.debug(type(data_new.result))
        data_new.result = resultType(**data_new.result)
        logger.debug(type(data_new.result))
        logger.debug(data_new)

    except Exception as ex:
        logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

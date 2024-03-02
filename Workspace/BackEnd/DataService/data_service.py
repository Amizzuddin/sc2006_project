import traceback
import requests
from requests.exceptions import RequestException, HTTPError, Timeout
import json
from dataclasses import dataclass, make_dataclass, fields
from dacite import from_dict, Config
from enum import Enum
from datetime import date, datetime
from typing import Any

if __name__ == "__main__":
    import sys
    from os.path import dirname, realpath, join
    import logging

    file_dir = dirname(realpath(__file__))
    file_dir = join(file_dir, "../../..")
    sys.path.insert(0, file_dir)

from Workspace.logger import logger
from Workspace.data_type import datasetType, storeyRange, remainingLease
from Workspace.BackEnd.DataService.response_type import resalePriceResponse


class DataService:
    def __init__(self) -> None:
        pass

    def execute(self) -> None:
        pass

    def get_dataset(self) -> None:
        dataset_search_url: str = "https://data.gov.sg/api/action/datastore_search?resource_id="
        dataset_url: list[str] = [
            "d_ea9ed51da2787afaf8e51f827c304208",  # Jan,2015 to Dec,2016
            "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",  # Jan,2017 onwards
        ]

        dataset = self.__get_data(dataset_search_url + dataset_url[0])

    def __get_data(self, api_url: str) -> dict[Any]:
        try:
            response = requests.get(api_url)
            if response.status_code != 200:
                raise HTTPError(response)

            logger.debug(type(response))
            return response.json()

        except:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")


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

        # data_new = resalePriceResponse(**data)
        data_new = from_dict(
            data_class=resalePriceResponse,
            data=data,
            config=Config(
                cast=[Enum, int, storeyRange, remainingLease],
                type_hooks={datetime: datasetType.month_conversion},
            ),
        )
        logger.debug(type(data_new))

        logger.debug(type(data_new.result))
        logger.debug(type(data_new.result.fields[0]))
        logger.debug(type(data_new.result.records[0]))
        # data_new.result = resultType(**data_new.result)
        # logger.debug(type(data_new.result))
        # logger.debug(data_new)
        logger.debug(data_new.result.records[0])

    except Exception as ex:
        logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

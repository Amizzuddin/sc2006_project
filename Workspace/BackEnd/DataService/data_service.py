import traceback
import requests
from requests.exceptions import RequestException, HTTPError, Timeout
import json
from dataclasses import dataclass, make_dataclass, fields
from dacite import from_dict, Config
from enum import Enum
from datetime import date, datetime
from typing import Any, Optional

if __name__ == "__main__":
    import sys
    from os.path import dirname, realpath, join
    import logging

    file_dir = dirname(realpath(__file__))
    file_dir = join(file_dir, "../../..")
    sys.path.insert(0, file_dir)

from Workspace.logger import logger
from Workspace.data_type import datasetType, storeyRange, remainingLease
from Workspace.BackEnd.DataService.response_type import resalePriceResponse, datasetApiLinks
from pandas import DataFrame


# NOTE: functions of class has to be async
class DataService:
    def __init__(self) -> None:
        self.dataset_urls: list[str] = [
            "d_ea9ed51da2787afaf8e51f827c304208",  # Jan,2015 to Dec,2016 last_link: &offset=37100
            # "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",  # Jan,2017 onwards
        ]
        logger.debug(self.dataset_urls)

    def execute(self) -> None:
        pass

    # note this will only get 100
    def get_dataset(self) -> None:
        dataset_search_url: str = "https://data.gov.sg/api/action/datastore_search?resource_id="

        dataset: list[datasetType] = list()

        for dataset_url in self.dataset_urls:
            temp_dataset = self.__get_all_data_from_single_api_dataset(dataset_search_url + dataset_url)

            if not temp_dataset:  # empty dataset
                continue

            dataset.extend(temp_dataset)

        logger.debug(len(dataset))
        # self.__dataclass_to_dataframe(dataset=dataset)

    def __is_new_dataset_available(self) -> bool:
        pass

    def __get_all_data_from_single_api_dataset(self, api_url: str) -> list[datasetType]:

        temp_dataset: list[datasetType] = list()
        # logger.debug(response_data["result"]["_links"])
        total_dataset: Optional[int] = None

        while True:
            logger.debug(api_url)
            response_data = self.__get_api_data(api_url)

            if response_data is None:
                return temp_dataset

            translated_response_data = from_dict(
                data_class=resalePriceResponse,
                data=response_data,
                config=Config(
                    cast=[Enum, int, storeyRange, remainingLease],
                    type_hooks={
                        datetime: lambda month_str: datetime.strptime(month_str, "%Y-%m"),
                        float: lambda str_input: float(str_input),
                        datasetApiLinks: lambda _links_dict: datasetApiLinks(**_links_dict),
                    },
                ),
            )

            if total_dataset is None:
                total_dataset = translated_response_data.result.total
                logger.debug(total_dataset)

            total_dataset
            logger.debug(len(translated_response_data.result.records))

            if not translated_response_data.result.records:  # no records
                break

            temp_dataset.extend(translated_response_data.result.records)

            logger.debug(api_url)
            if translated_response_data.result._links.prev is not None:
                logger.debug(translated_response_data.result._links.prev)
            logger.debug(translated_response_data.result._links.start)
            logger.debug(translated_response_data.result._links.next)

            split_api_url = api_url.split(translated_response_data.result._links.start)
            api_url = split_api_url[0] + translated_response_data.result._links.next

        logger.debug(len(temp_dataset))
        return temp_dataset

    def __dataclass_to_dataframe(self, dataset: list[datasetType]) -> DataFrame:
        logger.debug(len(dataset))
        # pass

    def __get_api_data(self, api_url: str) -> Optional[dict[str, Any]]:
        try:
            response = requests.get(api_url)
            if response.status_code != 200:
                raise HTTPError(response)

            logger.debug(type(response))
            return response.json()

        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting DataService Unit Test")

    dataService = DataService()
    dataService.get_dataset()

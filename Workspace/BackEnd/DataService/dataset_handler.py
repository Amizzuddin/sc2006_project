import traceback
import yaml
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from dacite import from_dict, Config
from enum import Enum
from dataclasses import dataclass, make_dataclass, fields, asdict
from pandas import DataFrame, read_csv
from typing import Any, Optional, Union
from pathlib import Path

# adding lines 5 to 9 so that able to import files from parent folder
import sys
from os import listdir
from os.path import dirname, realpath, join, isfile

current_file_dir = dirname(realpath(__file__))
file_dir = join(current_file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.logger import logger
from Workspace.BackEnd.DataService.config import manifestConfig
from Workspace.data_type import datasetType, storeyRange, remainingLease, locationTypeCode, flatTypeCode
from Workspace.common import storey_range_conversion, remaining_lease_conversion, town_conversion, flat_type_conversion
from Workspace.BackEnd.DataService.data_type import (
    resalePriceResponse,
    datasetApiLinks,
    recordsType,
    datasetManifest,
    manifestRangeType,
)
from Workspace.BackEnd.DataService.common import get_api_data

if __name__ == "__main__":
    import logging


class DatasetHandler:

    def __init__(self) -> None:
        self.dataset_search_url: str = "https://data.gov.sg/api/action/datastore_search?resource_id="
        self.dataset_urls: list[str] = [
            "d_ea9ed51da2787afaf8e51f827c304208",  # Jan,2015 to Dec,2016 last_link: &offset=37100
            "d_8b84c4ee58e3cfc0ece0d773c8ca6abc",  # Jan,2017 onwards
        ]
        logger.debug(self.dataset_urls)

        self.storage_folder = Path(f"{current_file_dir}/storage")
        logger.debug(self.storage_folder)
        self.storage_folder.mkdir(parents=True, exist_ok=True)

        manifest_file_name: str = "manifest.yml"
        self.manifest_filepath = Path(join(self.storage_folder, manifest_file_name))
        if not isfile(self.manifest_filepath):
            logger.warning(f"No manifest file found in '{self.manifest_filepath}' will generate one")
            self.__write_manifest()
        self.manifest_config = manifestConfig(self.manifest_filepath)
        self.manifest_config.load(self.manifest_filepath)
        logger.debug(self.manifest_config)
        self.__load_manifest()

        self.__get_all_datasets()

        # storage_file_name: str = "dataset.csv"
        # self.storage_file_directory = Path(join(self.storage_folder, storage_file_name))
        # if not isfile(self.storage_file_directory):
        #     logger.warning(f"No storage file found in '{self.storage_file_directory}'")
        #     dataset = self.__get_all_datasets()
        #     dataframe = self.__dataset_conversion(dataset=dataset)
        #     dataframe.to_csv(self.storage_file_directory, index=False)

        # self.update_dataset()

    def __create_year_range(self) -> None:
        pass

    def __write_manifest(self, manifest: Optional[manifestConfig] = None) -> None:

        temp = manifestConfig()
        if manifest is not None:
            temp = manifest

        try:
            with open(self.manifest_filepath, "w+") as file:
                temp = asdict(temp)
                logger.debug(temp)
                temp.pop("FILE_PATH")
                logger.debug(temp)
                yaml_output = yaml.dump(temp, default_flow_style=False)
                file.write(yaml_output)
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    def __load_manifest(self) -> manifestConfig:
        # logger.debug(temp)
        # return temp
        if not self.manifest_config.manifest:  # no config found

            self.__update_manifest()
            if not self.__is_dataset_in_storage():
                self.__get_all_datasets()
            # if listdir(self)

    def __update_manifest(self, data: Optional[datasetManifest] = None) -> None:

        if data is None:
            self.__generate_template_manifest()

        # elif isinstance(data)

        logger.debug(self.manifest_config)
        self.__write_manifest(self.manifest_config)

    def __generate_template_manifest(self) -> None:
        start_date = date(2015, 1, 1)
        today = datetime.now()
        end_date = date(today.year, today.month, 1)

        logger.debug(f"Generate template manifest from {start_date} to {end_date}")
        while start_date <= end_date:
            temp_manifest = datasetManifest(start_date)
            logger.debug(temp_manifest)
            start_date += relativedelta(years=1)

            if not self.manifest_config.manifest:
                self.manifest_config.manifest.append(temp_manifest)
                continue

            if not any(temp_manifest is manifest.start for manifest in self.manifest_config.manifest):
                self.manifest_config.manifest.append(temp_manifest)
                continue

        # logger.debug(self.manifest_config)
        # self.__write_manifest(self.manifest_config)

    def __is_dataset_in_storage(self) -> bool:
        logger.debug(listdir(self.storage_folder))
        for file in listdir(self.storage_folder):
            logger.debug(file)
            temp = file.split(sep=".")
            file_name = temp[0]
            file_extension = temp[-1]
            logger.debug(f"{file_name}.{file_extension}")
            if file_extension == "csv":
                return True

        return False

    def __get_all_datasets(self) -> list[datasetType]:
        dataset: list[datasetType] = list()

        for dataset_url in self.dataset_urls:
            temp_dataset = self.__get_dataset(self.dataset_search_url + dataset_url)
            if not temp_dataset:  # empty dataset
                continue
            dataset.extend(temp_dataset)

        logger.debug(len(dataset))
        return dataset

    def __get_dataset(self, api_url: str) -> list[datasetType]:
        logger.debug(api_url)
        temp_dataset: list[datasetType] = list()
        total_dataset: Optional[int] = None

        while True:
            response_data = get_api_data(api_url)

            if response_data is None:
                return temp_dataset

            translated_response_data = self.__translate_response_data(response_data=response_data)

            if total_dataset is None:  # purpose to check if api_dataset["total"] == monitored "total_dataset"
                total_dataset = translated_response_data.result.total
                logger.debug(total_dataset)

            if not self.__response_data_validation(translated_response_data):
                break

            # temp_dataset.extend(translated_response_data.result.records)

            # logger.debug(api_url)
            # if translated_response_data.result._links.prev is not None:
            #     logger.debug(translated_response_data.result._links.prev)
            # logger.debug(translated_response_data.result._links.start)
            # logger.debug(translated_response_data.result._links.next)

            # split_api_url = api_url.split(translated_response_data.result._links.start)
            # api_url = split_api_url[0] + translated_response_data.result._links.next

        logger.debug(len(temp_dataset))
        return temp_dataset

    def __response_data_validation(self, data: resalePriceResponse) -> None:

        logger.debug(len(data.result.records))

        if not data.result.records:  # no records
            return False

        dataset = data.result.records[0]
        dataset_start = dataset.month
        logger(dataset_start)

        retrieved_manifest: Optional[datasetManifest]
        for manifest in self.manifest_config.manifest:
            logger.debug(manifest)
            if (dataset_start >= manifest.start.date) and (dataset_start <= manifest.end.date):
                retrieved_manifest = manifest
                break

        if retrieved_manifest is None:
            # self.__update_manifest()
            # self.__dataset_checks(dataset)
            logger.warning(f"Unable to retrieve manifest for the given start dataset {dataset}")
            # this should not return false instead need to check with manifest first and do a check for second time

        logger.debug("Continue further checks")
        # if retrieved_manifest.

    def __update_storage_dataset(self) -> None:
        pass

    def __dataset_conversion(self, dataset: list[datasetType]) -> DataFrame:
        dataframe = DataFrame(dataset)
        logger.debug(f"\n{dataframe}")
        dataframe.drop("_id", axis="columns", inplace=True)  # NOTE: cannot access via object attributes
        logger.debug(f"\n{dataframe}")
        return dataframe

    def update_dataset(self) -> None:
        new_dataset_size = self.__get_api_dataset_size()
        if new_dataset_size == 0:
            return
        self.__update_storage_dataframe(new_dataset_size)

    def __get_api_dataset_size(self) -> int:
        current_dataset_size = len(read_csv(self.storage_file_directory))
        logger.debug(current_dataset_size)

        api_dataset_size: int = 0
        for dataset_url in self.dataset_urls:
            response_data = get_api_data(self.dataset_search_url + dataset_url)

            if response_data is None:  # Consider raise error?
                continue

            translated_response_date = self.__translate_response_data(response_data=response_data)
            api_dataset_size += translated_response_date.result.total

        return api_dataset_size

    def __update_storage_dataframe(self, new_dataset_size: int) -> bool:
        logger.debug(new_dataset_size)

    def get_dataframe(self) -> DataFrame:
        return read_csv(self.storage_file_directory)

    # REMARKS: This method gets all the dataset based on the given API (if start is provided all data received)

    def __translate_response_data(self, response_data: dict[str, Any]) -> resalePriceResponse:
        return from_dict(
            data_class=resalePriceResponse,
            data=response_data,
            config=Config(
                cast=[Enum, int],
                type_hooks={
                    datetime: lambda month_str: datetime.strptime(month_str, "%Y-%m"),
                    float: lambda str_input: float(str_input),
                    datasetApiLinks: lambda _links_dict: datasetApiLinks(**_links_dict),
                    storeyRange: storey_range_conversion,
                    remainingLease: remaining_lease_conversion,
                    locationTypeCode: town_conversion,
                    flatTypeCode: flat_type_conversion,
                },
            ),
        )


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting Dataset Handler Unit Test")

    datasetHandler = DatasetHandler()
    # datasetHandler.get_dataframe()

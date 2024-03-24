import traceback
import yaml
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from dacite import from_dict, Config
from enum import Enum
from dataclasses import dataclass, make_dataclass, fields, asdict
from dataclass_csv import DataclassWriter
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
    ResponseDataValidationResult,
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

        # Start(1): Generate manifest (with default values) if not exist and load manifest
        manifest_file_name: str = "manifest.yml"
        self.manifest_filepath = Path(join(self.storage_folder, manifest_file_name))
        if not isfile(self.manifest_filepath):
            logger.warning(f"No manifest file found in '{self.manifest_filepath}' will generate one")
            self.__write_manifest_file()
        self.manifest_config = manifestConfig(self.manifest_filepath)
        self.manifest_config.load(self.manifest_filepath)
        logger.debug(self.manifest_config)
        # End (1)

        self.__read_manifest()
        # self.__get_all_datasets()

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

    def __write_manifest_file(self, manifest: Optional[manifestConfig] = None) -> None:

        temp = manifestConfig()
        if manifest is not None:
            temp = manifest

        try:
            with open(self.manifest_filepath, "w+") as file:
                temp = asdict(temp)
                # logger.debug(temp)
                temp.pop("FILE_PATH")
                # logger.debug(temp)
                yaml_output = yaml.dump(temp, default_flow_style=False)
                file.write(yaml_output)
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    def __read_manifest(self) -> manifestConfig:
        logger.info("Read Manifest file")
        logger.debug(self.manifest_config.manifest)

        # Empty Manifest which happens only when manifest file does not exist in storage folder
        if not self.manifest_config.manifest:
            self.__update_manifest_file()

        # if there is missing dataset files
        missing_dataset_files = self.__get_missing_manifest_dataset_files()
        if missing_dataset_files:
            self.__get_missing_manifests_dataset_from_source(missing_manifest_datasets=missing_dataset_files)

        else:
            logger.debug("Verify dataset files versus manifest")

    def __update_manifest_file(self, data: Optional[datasetManifest] = None) -> None:

        if data is None:
            self.__generate_template_manifest()

        else:
            logger.debug(self.manifest_config)

        logger.debug(self.manifest_config)
        self.__write_manifest_file(self.manifest_config)

    def __generate_template_manifest(self) -> None:
        start_date = date(2015, 1, 1)
        today = datetime.now()
        end_date = date(today.year, today.month, 1)

        logger.debug(f"Generate template manifest from {start_date} to {end_date}")
        while start_date <= end_date:
            temp_manifest = datasetManifest(start_date)
            logger.debug(temp_manifest)
            start_date += relativedelta(years=1)

            if not any(temp_manifest == manifest for manifest in self.manifest_config.manifest):
                self.manifest_config.manifest.append(temp_manifest)
                continue

    def __get_missing_manifest_dataset_files(self) -> list[datasetManifest]:
        files_in_dataset_folder = listdir(self.storage_folder)
        files_in_dataset_folder = list(dict.fromkeys(files_in_dataset_folder))  # remove duplicates
        logger.debug(f"Files in dataset folder: {files_in_dataset_folder}")

        missing_dataset_files: list[datasetManifest] = []

        for dataset_manifest in self.manifest_config.manifest:
            logger.debug(dataset_manifest)

            if any(dataset_manifest.file == dataset_file for dataset_file in files_in_dataset_folder):
                continue

            missing_dataset_files.append(dataset_manifest)

        logger.debug(f"Missing dataset files: {missing_dataset_files}")
        return missing_dataset_files

    # This will attempt to get all the dataset in the self.dataset_urls
    def __get_missing_manifests_dataset_from_source(self, missing_manifest_datasets: list[datasetManifest]) -> None:

        for dataset_url in self.dataset_urls:

            download_api_url = self.dataset_search_url + dataset_url

            for missing_manifest_dataset in missing_manifest_datasets.copy():
                logger.debug(f"Retrieving {missing_manifest_dataset} dataset By API")
                logger.debug(download_api_url)
                _retrieved_dataset, download_api_url = self.__get_dataset_by_manifest(
                    api_url=download_api_url, manifest=missing_manifest_dataset
                )
                logger.debug(download_api_url)
                missing_manifest_datasets.pop()

        # return dataset

    # This retrieve dataset from source
    def __get_dataset_by_manifest(self, api_url: str, manifest: datasetManifest) -> tuple[list[datasetType], str]:
        temp_dataset: list[recordsType] = list()

        while True:
            logger.debug(api_url)
            response_data = get_api_data(api_url)
            # logger.debug(response_data)

            if response_data is None:
                return temp_dataset

            translated_response_data = self.__translate_response_data(response_data=response_data)
            # logger.debug(translated_response_data)

            validation_result = self.__validate_response_data(
                data=translated_response_data, manifest=manifest, api_url=api_url
            )
            logger.debug(validation_result)

            if validation_result is ResponseDataValidationResult.STOP:
                return temp_dataset, api_url

            elif validation_result is ResponseDataValidationResult.SKIP:
                # Instead of scanning the data, try to search the previous year manifest and retrieve the url
                current_manifest_config_index = self.manifest_config.manifest.index(manifest)
                logger.debug(current_manifest_config_index)
                previous_manifest = self.manifest_config.manifest[current_manifest_config_index - 1]
                logger.debug(previous_manifest)

                api_url = previous_manifest.end.link
                if not api_url:  # meaning manifest is template version but it should not happen
                    api_url = self.__get_next_api_url(api_url=api_url, response_data=translated_response_data)
                continue

            if validation_result is ResponseDataValidationResult.START:
                temp_dataset = self.__filter_response_date_based_on_manifest_date_range(
                    manifest=manifest, datasets=translated_response_data.result.records, process_type=validation_result
                )
                manifest.start.link = api_url
                manifest.total = len(temp_dataset)
                self.__update_manifest_file(manifest)
                api_url = self.__get_next_api_url(api_url=api_url, response_data=translated_response_data)

            elif validation_result is ResponseDataValidationResult.CONTINUE:
                temp_dataset.extend(translated_response_data.result.records)
                api_url = self.__get_next_api_url(api_url=api_url, response_data=translated_response_data)
                continue

            elif validation_result is ResponseDataValidationResult.END:
                temp_dataset.extend(translated_response_data.result.records)
                temp_dataset = self.__filter_response_date_based_on_manifest_date_range(
                    manifest=manifest, datasets=temp_dataset, process_type=validation_result
                )
                manifest.end.link = api_url
                manifest.total = len(temp_dataset)
                self.__update_manifest_file(manifest)
                self.__write_dateset_file(manifest=manifest, dataset=temp_dataset)
                return temp_dataset, api_url

    def __translate_response_data(self, response_data: dict[str, Any]) -> resalePriceResponse:
        return from_dict(
            data_class=resalePriceResponse,
            data=response_data,
            config=Config(
                cast=[Enum, int],
                type_hooks={
                    date: lambda month_str: datetime.strptime(month_str, "%Y-%m").date(),
                    float: lambda str_input: float(str_input),
                    datasetApiLinks: lambda _links_dict: datasetApiLinks(**_links_dict),
                    storeyRange: storey_range_conversion,
                    remainingLease: remaining_lease_conversion,
                    locationTypeCode: town_conversion,
                    flatTypeCode: flat_type_conversion,
                },
            ),
        )

    def __validate_response_data(
        self, data: resalePriceResponse, manifest: datasetManifest, api_url: str
    ) -> ResponseDataValidationResult:

        logger.debug(len(data.result.records))

        # if not data.result.records:  # no records
        #     return ResponseDataValidationResult.STOP

        first_data_records = data.result.records[0]
        last_data_records = data.result.records[-1]

        stop_condition = not data.result.records  # no records

        end_condition = (last_data_records.month > (manifest.end.date + relativedelta(days=1))) or (
            len(data.result.records) < 100
        )

        continue_condition = (
            (first_data_records.month >= manifest.start.date)
            and (last_data_records.month <= manifest.end.date)
            and (not end_condition)
        )

        start_condition = (
            (last_data_records.month >= manifest.start.date)
            and (last_data_records.month <= manifest.end.date)
            and (not end_condition)
            and (not continue_condition)
        )

        skip_condition = (
            (first_data_records.month < manifest.start.date)
            and (last_data_records.month < manifest.end.date)
            and (not stop_condition)
            and (not start_condition)
        )

        logger.debug(
            f"{first_data_records.month} VS {manifest.start.date}, {last_data_records.month} VS {manifest.end.date} [{stop_condition}, {skip_condition}, {start_condition}, {continue_condition}, {end_condition}]"
        )
        if skip_condition:
            return ResponseDataValidationResult.SKIP

        if start_condition:
            return ResponseDataValidationResult.START

        if continue_condition:
            return ResponseDataValidationResult.CONTINUE

        if end_condition:
            return ResponseDataValidationResult.END

        return ResponseDataValidationResult.STOP

    def __get_next_api_url(self, api_url: str, response_data: resalePriceResponse) -> str:
        # logger.debug(response_data.result._links.start)
        logger.debug(api_url)
        logger.debug(response_data.result._links.next)
        if response_data.result._links.prev is not None:
            logger.debug(response_data.result._links.prev)

        split_api_url = api_url.split(response_data.result._links.start)
        new_api_url = split_api_url[0] + response_data.result._links.next
        logger.debug(new_api_url)
        return new_api_url

    def __filter_response_date_based_on_manifest_date_range(
        self, manifest: datasetManifest, datasets: list[recordsType], process_type: ResponseDataValidationResult
    ) -> list[recordsType]:

        logger.debug(len(datasets))

        if process_type is ResponseDataValidationResult.START:
            dataset_copy = datasets.copy()
            for dataset in dataset_copy:
                # logger.debug(f"{dataset.month} VS {manifest.start.date} [{dataset.month >= manifest.start.date}]")
                if dataset.month >= manifest.start.date:
                    break
                datasets.pop(0)

        elif process_type is ResponseDataValidationResult.END:
            for dataset in reversed(datasets):
                # logger.debug(f"{dataset.month} VS {manifest.end.date} [{dataset.month <= manifest.end.date}]")
                if dataset.month <= manifest.end.date:
                    break
                datasets.pop(-1)
        else:
            raise NotImplementedError()

        logger.debug(len(datasets))
        return datasets

    def __write_dateset_file(self, manifest: datasetManifest, dataset: list[recordsType]) -> None:
        dataset_file_name = manifest.file
        dataset_filepath = Path(join(self.storage_folder, dataset_file_name))
        logger.debug(f"Write dataset file to {dataset_filepath}")

        try:
            with open(dataset_filepath, "w+") as file:
                writer = DataclassWriter(file, dataset, recordsType)
                writer.write()
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    # def __update_manifest(self, )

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


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting Dataset Handler Unit Test")

    datasetHandler = DatasetHandler()
    # datasetHandler.get_dataframe()

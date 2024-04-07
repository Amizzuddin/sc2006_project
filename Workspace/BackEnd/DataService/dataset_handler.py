"""
@File    :   ~/sc2006_project/Workspace/BackEnd/DataService/dataset_handler.py
@Time    :   2024/04/07 21:38:01
@Author  :   Amizzuddin Amin Chan
@Desc    :   Handles Datasets with the following actions:
            1) Retrieving datasets from source (API)
            2) Convert Response dataset into common dataclass
            3) Store datasets locally (.csv) based on year
            4) Validate and Update local stored dataset with source (API)
            5) Keeps tracks of dataset information (by year) using manifest.yaml
            6) Provide interface method for retrieval of datasets (pandas.Dataframe) for prediction
"""

import traceback
from dataclasses import asdict, dataclass, field
from datetime import date, datetime
from enum import Enum
from os import listdir
from os.path import dirname, isfile, join, realpath
from pathlib import Path
from typing import Any, Optional

import yaml
from dacite import Config, from_dict
from dataclass_csv import DataclassReader, DataclassWriter
from dataclasses_json import dataclass_json
from dateutil.relativedelta import relativedelta
from pandas import DataFrame, concat, read_csv
from yamldataclassconfig import YamlDataClassConfig

from Workspace.BackEnd.common import (
    flat_type_conversion,
    remaining_lease_conversion,
    storey_range_conversion,
    town_conversion,
)
from Workspace.BackEnd.data_type import (
    flatTypeCode,
    locationTypeCode,
    remainingLease,
    storeyRange,
)
from Workspace.BackEnd.DataService.common import get_api_data
from Workspace.BackEnd.DataService.data_type import (
    ResponseDataValidationResult,
    datasetApiLinks,
    datasetManifest,
    recordsType,
    resalePriceResponse,
)
from Workspace.data_type import EnumMemberCode, GenericEnumBase
from Workspace.logger import logger


# NOTE: Manifest data format
@dataclass_json
@dataclass
class manifestConfig(YamlDataClassConfig):  # type: ignore
    manifest: list[datasetManifest] = field(default_factory=lambda: [])


class DatasetHandler:

    def __init__(self, storage_folder: Optional[Path] = None) -> None:
        self.dataset_search_url: str = (
            "https://data.gov.sg/api/action/datastore_search?resource_id="
        )

        today = datetime.now()
        self.url_to_dataset_mapping: dict[str, tuple[date, date]] = {
            "d_ea9ed51da2787afaf8e51f827c304208": (
                date(2015, 1, 1),
                date(2016, 12, 1),
            ),  # Jan,2015 to Dec,2016 last_link: &offset=37100
            "d_8b84c4ee58e3cfc0ece0d773c8ca6abc": (
                date(2017, 1, 1),
                date(today.year, today.month, 1),
            ),  # Jan,2017 onwards
        }
        logger.debug(self.url_to_dataset_mapping)

        current_file_dir = dirname(realpath(__file__))
        self.storage_folder = (
            Path(f"{current_file_dir}/storage")
            if storage_folder is None
            else storage_folder
        )
        logger.debug(self.storage_folder)

        self.storage_folder.mkdir(parents=True, exist_ok=True)

        # Generate manifest (with default values) if not exist and load manifest
        manifest_file_name: str = "manifest.yml"
        self.manifest_filepath = Path(join(self.storage_folder, manifest_file_name))
        if not isfile(self.manifest_filepath):
            logger.warning(
                f"No manifest file found in '{self.manifest_filepath}' will generate one"
            )
            self.__write_manifest_file()
        self.manifest_config = manifestConfig(self.manifest_filepath)
        self.manifest_config.load(self.manifest_filepath)
        logger.debug(self.manifest_config)

    def __write_manifest_file(self, manifest: Optional[manifestConfig] = None) -> None:

        temp_manifest = manifestConfig()
        if manifest is not None:
            temp_manifest = manifest

        try:
            with open(self.manifest_filepath, "w+") as file:
                temp = asdict(temp_manifest)
                temp.pop("FILE_PATH")
                yaml_output = yaml.dump(temp, default_flow_style=False)
                file.write(yaml_output)
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    def __validate_manifest(self) -> None:
        logger.info("Validate Manifest")
        logger.debug(self.manifest_config.manifest)

        # Empty Manifest which happens only when manifest file does not exist in storage folder
        if not self.manifest_config.manifest:
            self.__update_manifest_file()

    def __validate_datasets(self) -> None:
        logger.info("Validate datasets")
        # if there is missing dataset files
        missing_dataset_files = self.__get_missing_manifest_dataset_files()
        if missing_dataset_files:
            self.__get_missing_manifests_dataset_files_from_source(
                missing_manifest_datasets=missing_dataset_files
            )
            if len(missing_dataset_files) == len(self.manifest_config.manifest):
                return

        self.__validate_manifest_and_dataset_with_source()

    def __update_manifest_file(self, data: Optional[datasetManifest] = None) -> None:

        if data is None:
            self.__generate_template_manifest()

        logger.debug(self.manifest_config)
        self.__write_manifest_file(self.manifest_config)

    def __generate_template_manifest(self) -> None:
        first_url_element = self.url_to_dataset_mapping.get(
            list(self.url_to_dataset_mapping.keys())[0]
        )
        last_url_element = self.url_to_dataset_mapping.get(
            list(self.url_to_dataset_mapping.keys())[-1]
        )
        if first_url_element is None or last_url_element is None:
            raise RuntimeError("Unable to retrieve dictionary member")
        start_date = first_url_element[0]
        end_date = last_url_element[-1]

        logger.debug(f"Generate template manifest from {start_date} to {end_date}")
        while start_date <= end_date:
            temp_manifest = datasetManifest(start_date)
            logger.debug(temp_manifest)
            start_date += relativedelta(years=1)

            if not any(
                temp_manifest == manifest for manifest in self.manifest_config.manifest
            ):
                self.manifest_config.manifest.append(temp_manifest)
                continue

    def __get_missing_manifest_dataset_files(self) -> list[datasetManifest]:
        files_in_dataset_folder = listdir(self.storage_folder)
        files_in_dataset_folder = list(
            dict.fromkeys(files_in_dataset_folder)
        )  # remove duplicates
        logger.debug(f"Files in dataset folder: {files_in_dataset_folder}")

        missing_dataset_files: list[datasetManifest] = []

        for dataset_manifest in self.manifest_config.manifest:
            logger.debug(dataset_manifest)

            if any(
                dataset_manifest.file == dataset_file
                for dataset_file in files_in_dataset_folder
            ):
                continue

            missing_dataset_files.append(dataset_manifest)

        logger.debug(f"Missing dataset files: {missing_dataset_files}")
        return missing_dataset_files

    # This will attempt to get all the dataset in the self.url_to_dataset_mapping
    def __get_missing_manifests_dataset_files_from_source(
        self, missing_manifest_datasets: list[datasetManifest]
    ) -> None:

        start_dataset_url = list(self.url_to_dataset_mapping.keys())[0]
        download_api_url = self.dataset_search_url + start_dataset_url

        for missing_manifest_dataset in missing_manifest_datasets.copy():
            logger.debug(f"Retrieving {missing_manifest_dataset} dataset By API")
            logger.debug(download_api_url)
            retrieved_dataset, download_api_url = (
                self.__get_and_update_manifest_dataset_from_source(
                    api_url=download_api_url, manifest=missing_manifest_dataset
                )
            )
            logger.debug(f"[{len(retrieved_dataset)}] {download_api_url}")
            if len(retrieved_dataset) == 0:
                break
            missing_manifest_datasets.pop()

    # This retrieve dataset from source
    def __get_and_update_manifest_dataset_from_source(
        self, api_url: str, manifest: datasetManifest
    ) -> tuple[list[recordsType], str]:
        temp_dataset: list[recordsType] = []
        validation_result: Optional[ResponseDataValidationResult] = None
        while True:
            logger.debug(api_url)
            response_data = get_api_data(api_url)
            # logger.debug(response_data)

            if response_data is None:
                return temp_dataset, ""

            translated_response_data = self.__translate_response_data(
                response_data=response_data
            )
            # logger.debug(translated_response_data)

            validation_result = self.__validate_response_data(
                data=translated_response_data,
                manifest=manifest,
                last_validation_result=validation_result,
            )
            logger.debug(validation_result)

            if validation_result is ResponseDataValidationResult.STOP:
                return temp_dataset, api_url

            elif validation_result is ResponseDataValidationResult.SKIP:
                # Instead of scanning the data, try to search the previous year manifest and retrieve the url
                current_manifest_config_index = self.manifest_config.manifest.index(
                    manifest
                )
                logger.debug(current_manifest_config_index)
                previous_manifest = self.manifest_config.manifest[
                    current_manifest_config_index - 1
                ]
                logger.debug(previous_manifest)

                first_url_element = self.url_to_dataset_mapping.get(
                    list(self.url_to_dataset_mapping.keys())[0]
                )
                if first_url_element is None:
                    raise RuntimeError("Unable to retrieve dictionary member")

                if previous_manifest.end.date != first_url_element[-1]:
                    api_url = previous_manifest.end.link

                else:
                    second_url_element = self.url_to_dataset_mapping.get(
                        list(self.url_to_dataset_mapping.keys())[1]
                    )
                    if second_url_element is None:
                        raise RuntimeError("Unable to retrieve dictionary member")
                    api_url = (
                        self.dataset_search_url
                        + list(self.url_to_dataset_mapping.keys())[1]
                    )

                if (
                    not api_url
                ):  # meaning manifest is template version but it should not happen
                    # api_url = self.__get_next_api_url(api_url=api_url, response_data=translated_response_data)
                    logger.error(f"Unable to determine api_url for {manifest}")
                    raise RuntimeError()
                continue

            if validation_result is ResponseDataValidationResult.START:
                temp_dataset = self.__filter_response_date_based_on_manifest_date_range(
                    manifest=manifest,
                    datasets=translated_response_data.result.records,
                    process_type=validation_result,
                )
                manifest.start.link = api_url
                manifest.total = len(temp_dataset)
                self.__update_manifest_file(manifest)
                api_url = self.__get_next_api_url(
                    api_url=api_url, response_data=translated_response_data
                )

            elif validation_result is ResponseDataValidationResult.CONTINUE:
                temp_dataset.extend(translated_response_data.result.records)
                api_url = self.__get_next_api_url(
                    api_url=api_url, response_data=translated_response_data
                )
                continue

            elif validation_result is ResponseDataValidationResult.END:
                temp_dataset.extend(translated_response_data.result.records)
                temp_dataset = self.__filter_response_date_based_on_manifest_date_range(
                    manifest=manifest,
                    datasets=temp_dataset,
                    process_type=validation_result,
                )
                manifest.end.link = api_url
                manifest.total = len(temp_dataset)
                self.__update_manifest_file(manifest)
                self.__write_dataset_file(manifest=manifest, dataset=temp_dataset)
                return temp_dataset, api_url

    def __response_data_api_links_conversion(
        self, data: dict[str, str]
    ) -> datasetApiLinks:
        # logger.debug(data)
        return datasetApiLinks(**data)

    def __translate_response_data(
        self, response_data: dict[str, Any]
    ) -> resalePriceResponse:
        logger.debug(response_data)
        return from_dict(
            data_class=resalePriceResponse,
            data=response_data,
            config=Config(
                cast=[Enum, int],
                type_hooks={
                    date: lambda month_str: datetime.strptime(
                        month_str, "%Y-%m"
                    ).date(),
                    float: lambda str_input: float(str_input),
                    datasetApiLinks: self.__response_data_api_links_conversion,
                    # lambda _links_dict: datasetApiLinks(**_links_dict),
                    storeyRange: storey_range_conversion,
                    remainingLease: remaining_lease_conversion,
                    locationTypeCode: town_conversion,
                    flatTypeCode: flat_type_conversion,
                    EnumMemberCode: GenericEnumBase.to_enum_code,
                },
            ),
        )

    def __validate_response_data(
        self,
        data: resalePriceResponse,
        manifest: datasetManifest,
        last_validation_result: Optional[ResponseDataValidationResult],
    ) -> ResponseDataValidationResult:

        logger.debug(len(data.result.records))

        first_data_records = data.result.records[0]
        last_data_records = data.result.records[-1]

        stop_condition = not data.result.records  # no records

        # Max data retrieve at one time is 100
        end_condition = (last_data_records.month > manifest.end.date) or (
            len(data.result.records) < 100
        )

        start_condition = (
            (last_data_records.month >= manifest.start.date)
            and (last_data_records.month <= manifest.end.date)
            and (
                last_validation_result is None
                or last_validation_result is ResponseDataValidationResult.SKIP
            )
        )

        continue_condition = (
            (first_data_records.month >= manifest.start.date)
            and (last_data_records.month <= manifest.end.date)
            and (not end_condition)
            and (
                last_validation_result is ResponseDataValidationResult.START
                or last_validation_result is ResponseDataValidationResult.CONTINUE
            )
        )

        skip_condition = (
            (first_data_records.month < manifest.start.date)
            and (last_data_records.month < manifest.end.date)
            and (not stop_condition)
            and (not start_condition)
        )

        print_message = f"{first_data_records.month} VS {manifest.start.date}, "
        print_message += f"{last_data_records.month} VS {manifest.end.date} "
        print_message += f"[{stop_condition}, {skip_condition}, {start_condition}, "
        print_message += f"{continue_condition}, {end_condition}]"
        logger.debug(print_message)

        if skip_condition:
            return ResponseDataValidationResult.SKIP

        if start_condition:
            return ResponseDataValidationResult.START

        if continue_condition:
            return ResponseDataValidationResult.CONTINUE

        if end_condition:
            return ResponseDataValidationResult.END

        return ResponseDataValidationResult.STOP

    def __get_next_api_url(
        self, api_url: str, response_data: resalePriceResponse
    ) -> str:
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
        self,
        manifest: datasetManifest,
        datasets: list[recordsType],
        process_type: ResponseDataValidationResult,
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

    def __write_dataset_file(
        self, manifest: datasetManifest, dataset: list[recordsType]
    ) -> None:
        dataset_file_name = manifest.file
        dataset_filepath = Path(join(self.storage_folder, dataset_file_name))
        logger.debug(f"Write dataset file to {dataset_filepath}")

        try:
            with open(dataset_filepath, "w+") as file:
                writer = DataclassWriter(file, dataset, recordsType)
                writer.write()
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    def __read_dataset_file(self, manifest: datasetManifest) -> list[recordsType]:
        dataset_file_name = manifest.file
        dataset_filepath = Path(join(self.storage_folder, dataset_file_name))
        logger.debug(f"Read dataset file to {dataset_filepath}")
        datasets: list[recordsType] = []
        try:
            with open(dataset_filepath) as file:
                records = DataclassReader(file, recordsType, validate_header=False)
                record: recordsType
                for record in records:
                    datasets.append(record)
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

        return datasets

    def __validate_manifest_and_dataset_with_source(self) -> None:
        logger.debug("Validate manifest and datasets with source")

        for dataset_url, date_range in self.url_to_dataset_mapping.items():

            api_url = self.dataset_search_url + dataset_url
            response_data = get_api_data(api_url)
            if response_data is None:
                raise RuntimeError("Api response of type `None`")
            translated_response_data = self.__translate_response_data(
                response_data=response_data
            )

            manifests_in_date_range = self.__get_manifest_within_date_range(
                date_range=date_range
            )

            while True:

                manifest_total_dataset, stored_total_datasets = (
                    self.__get_manifest_and_stored_total_dataset(
                        api_url=api_url,
                        date_range=date_range,
                        manifests=manifests_in_date_range,
                    )
                )

                logger.debug(
                    f"{manifest_total_dataset} VS {translated_response_data.result.total} VS {stored_total_datasets}"
                )
                if (
                    translated_response_data.result.total == manifest_total_dataset
                    and translated_response_data.result.total == stored_total_datasets
                ):
                    break

                logger.debug("Validate stored dataset with source")
                lastest_manifest = manifests_in_date_range[-1]
                self.__get_and_update_manifest_dataset_from_source(
                    api_url=lastest_manifest.start.link, manifest=lastest_manifest
                )

    def __get_manifest_within_date_range(
        self, date_range: tuple[date, date]
    ) -> list[datasetManifest]:
        start_date = date_range[0]
        end_date = date_range[-1]
        return_manifests: list[datasetManifest] = []
        for manifest in self.manifest_config.manifest:
            if (manifest.start.date.year >= start_date.year) and (
                manifest.end.date.year <= end_date.year
            ):
                return_manifests.append(manifest)
        logger.debug(return_manifests)
        return return_manifests

    # This search is done in reverse search due to data is arrange in ascending order. meaning new data is at the back
    def __get_manifest_and_stored_total_dataset(
        self,
        api_url: str,
        date_range: tuple[date, date],
        manifests: list[datasetManifest],
    ) -> tuple[int, int]:
        start_date = date_range[0]
        end_date = date_range[-1]
        manifest_total_dataset: int = 0
        dataset_total: int = 0

        logger.debug(f"Validate manifest total dataset from {start_date} to {end_date}")
        for manifest in manifests:

            if not manifest.is_complete_manifest():
                self.__get_and_update_manifest_dataset_from_source(
                    api_url=api_url, manifest=manifest
                )

            # logger.debug(
            #     f"{(manifest.start.date.year >= start_date.year) and (manifest.end.date.year <= end_date.year)}"
            # )
            if (manifest.start.date.year >= start_date.year) and (
                manifest.end.date.year <= end_date.year
            ):
                manifest_total_dataset += manifest.total
                dataset_total += len(self.__read_dataset_file(manifest=manifest))

        return manifest_total_dataset, dataset_total

    def validate_storage(self) -> None:
        self.__validate_manifest()
        self.__validate_datasets()

    def get_dataframe(self) -> DataFrame:
        # check if there is any updates of dataset from source
        self.__validate_manifest_and_dataset_with_source()

        stored_dataset_files: list[Path] = [
            Path(join(self.storage_folder, str(dataset_file.file)))
            for dataset_file in self.manifest_config.manifest
        ]
        logger.debug(stored_dataset_files)

        dataframe = [read_csv(file) for file in stored_dataset_files]
        logger.debug(dataframe)
        dataframe = concat(dataframe, ignore_index=True)
        # logger.debug(dataframe)
        return dataframe

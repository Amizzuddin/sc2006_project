"""
@File    :   ~/sc2006_project/Workspace/BackEnd/AnalysisService/analysis_service.py
@Time    :   2024/04/07 21:45:02
@Author  :   Darshankrishna Sunu Rethi
@Desc    :   Handles Dataset Analysis with the following actions:
            1) Data clean up retreive from DatasetHandler
            2) Execute training and store models (.sav) files
            3) Perform prediction based on predictParameters (request made by FrontEnd)
"""

import pickle
import traceback
from dataclasses import asdict, fields
from os.path import dirname, realpath
from pathlib import Path
from typing import Optional

import numpy
from pandas import DataFrame
from sklearn.model_selection import train_test_split
from sklearn.neighbors._regression import KNeighborsRegressor
from sklearn.preprocessing._data import StandardScaler

from Workspace.BackEnd.common import logger
from Workspace.BackEnd.data_type import recordsTypeLabels
from Workspace.data_type import predictPriceParameters


class AnalysisHandler:
    def __init__(self, storage_folder: Optional[Path] = None) -> None:
        current_file_dir = dirname(realpath(__file__))
        storage_folder = (
            Path(f"{current_file_dir}/storage")
            if storage_folder is None
            else storage_folder
        )
        self.scaler_filepath = Path(f"{storage_folder}/scaler.sav")
        self.model_filepath = Path(f"{storage_folder}/hdbknn.sav")
        logger.debug(f"{self.scaler_filepath}, {self.model_filepath}")

    def __clean_up_data(self, dataframe: DataFrame) -> DataFrame:
        logger.info("Clean up data for analysis")
        logger.debug(dataframe.dtypes)

        """
        town                     int64
        flat_type                int64
        block                   object
        street_name             object
        storey_range             int64
        floor_area_sqm         float64
        flat_model              object
        lease_commence_date      int64
        remaining_lease          int64
        resale_price           float64
        _id                      int64
        """

        keep_columns = [label.name for label in fields(predictPriceParameters)] + [
            recordsTypeLabels.RESALE_PRICE.value
        ]
        logger.debug(keep_columns)
        dataframe = dataframe[dataframe.columns.intersection(keep_columns)]
        logger.debug(dataframe.dtypes)
        return dataframe

    def __save_train_files(
        self, knn: KNeighborsRegressor, s_scaler: StandardScaler
    ) -> None:
        logger.info("Saving Training Files...")
        try:
            with open(self.model_filepath, "wb") as file:
                pickle.dump(knn, file)

            with open(self.scaler_filepath, "wb") as file:
                pickle.dump(s_scaler, file)

        except Exception:
            raise RuntimeError(
                f"Unable to save training files.\n{traceback.format_exc()}"
            )

    def train(self, dataframe: DataFrame) -> None:

        dataframe = self.__clean_up_data(dataframe)

        X = dataframe.drop([recordsTypeLabels.RESALE_PRICE.value], axis=1)
        y = dataframe[recordsTypeLabels.RESALE_PRICE.value]
        X = X.values
        y = y.values

        # Splitting Train and Test
        X_train: numpy.ndarray
        X_test: numpy.ndarray
        y_train: numpy.ndarray
        y_test: numpy.ndarray
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=101
        )
        s_scaler = StandardScaler()
        X_train = s_scaler.fit_transform(X_train.astype(numpy.float64))
        X_test = s_scaler.transform(X_test.astype(numpy.float64))

        knn = KNeighborsRegressor(algorithm="brute")
        knn.fit(X_train, y_train)

        result = knn.score(X_test, y_test)
        logger.debug(f"Model Score: {result}")

        try:
            self.__save_train_files(knn=knn, s_scaler=s_scaler)
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    def __load_training_files(
        self,
    ) -> Optional[tuple[KNeighborsRegressor, StandardScaler]]:
        logger.info("Load Training Files..")

        try:
            with open(self.model_filepath, "rb") as file:
                loaded_model: KNeighborsRegressor = pickle.load(file)
            with open(self.scaler_filepath, "rb") as file:
                s_scaler: StandardScaler = pickle.load(file)
                return loaded_model, s_scaler
        except Exception:
            raise RuntimeError(
                f"Unable to save training files.\n{traceback.format_exc()}"
            )

    def predictPrice(self, parameters: predictPriceParameters) -> numpy.float64:
        logger.debug(parameters)

        dataframe = DataFrame.from_records([asdict(parameters)])
        logger.debug(dataframe)

        data = dataframe.values
        logger.debug(data)

        load_result = self.__load_training_files()
        if load_result is None:
            raise RuntimeError("Unable to load training files")
        model = load_result[0]
        s_scaler = load_result[1]

        scaler_result = s_scaler.transform(data.astype(numpy.float64))
        logger.debug(scaler_result)

        prediction: numpy.ndarray = model.predict(scaler_result)
        logger.debug(prediction)
        logger.debug(type(prediction[0]))

        # what happens if the array size > 1?
        return prediction[0]

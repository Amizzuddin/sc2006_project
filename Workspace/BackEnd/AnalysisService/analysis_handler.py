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

import numpy
from pandas import DataFrame
from sklearn.model_selection import train_test_split
from sklearn.neighbors._regression import KNeighborsRegressor
from sklearn.preprocessing._data import StandardScaler

from Workspace.BackEnd.common import logger
from Workspace.BackEnd.data_type import recordsTypeLabels
from Workspace.data_type import predictPriceParameters


class AnalysisHandler:
    def __init__(self) -> None:
        current_file_dir = dirname(realpath(__file__))
        storage_folder = f"{current_file_dir}/storage"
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

    def train(self, dataframe: DataFrame) -> None:

        dataframe = self.__clean_up_data(dataframe)
        dataframe = dataframe.copy()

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
        # logger.debug(f"{type(X_train)}, {type(X_test)}, {type(y_train)}, {type(y_test)}")
        s_scaler = StandardScaler()
        X_train = s_scaler.fit_transform(X_train.astype(numpy.float64))
        X_test = s_scaler.transform(X_test.astype(numpy.float64))

        knn = KNeighborsRegressor(algorithm="brute")

        knn.fit(X_train, y_train)

        # save model
        filename = "hdbknn.sav"
        scalername = "scaler.sav"
        # pickle.dump(knn, open(filename, "wb"))
        # pickle.dump(s_scaler, open(scalername, "wb"))
        with open(filename, "wb") as file:
            pickle.dump(knn, file)

        with open(scalername, "wb") as file:
            pickle.dump(s_scaler, file)

        # loaded_model = pickle.load(open(filename, "rb"))
        with open(filename, "rb") as file:
            loaded_model = pickle.load(file)

        logger.debug(type(loaded_model))
        result = loaded_model.score(X_test, y_test)

        print(result)

    def predictPrice(self, parameters: predictPriceParameters) -> numpy.float64:

        logger.debug(f"Input: {parameters}")
        # feature_values = list(asdict(parameters).values())
        # logger.debug(feature_values)
        dataframe = DataFrame.from_records([asdict(parameters)])
        logger.debug(dataframe)

        data = dataframe.values
        logger.debug(data)

        try:
            with open(self.scaler_filepath, "rb") as file:
                s_scaler: StandardScaler = pickle.load(file)
                # logger.debug(type(s_scaler))
        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

        scaler_result = s_scaler.transform(data.astype(numpy.float64))
        logger.debug(scaler_result)

        try:
            with open(self.model_filepath, "rb") as file:
                model: KNeighborsRegressor = pickle.load(file)
                # logger.debug(type(model))

        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

        prediction: numpy.ndarray = model.predict(scaler_result)
        # logger.debug(type(prediction))
        logger.debug(prediction)
        logger.debug(type(prediction[0]))

        # what happens if the array size > 1?
        return prediction[0]

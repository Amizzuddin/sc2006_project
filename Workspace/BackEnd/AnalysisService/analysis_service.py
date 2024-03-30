import pickle
import traceback
from dataclasses import asdict
from pathlib import Path

import numpy
from pandas import DataFrame
from sklearn.neighbors._regression import KNeighborsRegressor
from sklearn.preprocessing._data import StandardScaler

from Workspace.common import logger
from Workspace.data_type import predictPriceParameters

# from sklearn.model_selection import train_test_split


class AnalysisService:
    def __init__(self) -> None:
        self.scaler_filepath = Path("scaler.sav")
        self.model_filepath = Path("hdbknn.sav")

    # def train(self, dataframe: DataFrame) -> None:

    #     dataframe = dataframe.copy()

    #     X = dataframe.drop("resale_price", axis=1)
    #     y = dataframe["resale_price"]
    #     X = X.values
    #     y = y.values

    #     # Splitting Train and Test

    #     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=101)

    #     s_scaler = StandardScaler()
    #     X_train = s_scaler.fit_transform(X_train.astype(numpy.float64))
    #     X_test = s_scaler.transform(X_test.astype(numpy.float64))

    #     knn = KNeighborsRegressor(algorithm="brute")

    #     knn.fit(X_train, y_train)

    #     # save model
    #     filename = "hdbknn.sav"
    #     scalername = "scaler.sav"
    #     pickle.dump(knn, open(filename, "wb"))
    #     pickle.dump(s_scaler, open(scalername, "wb"))

    #     loaded_model = pickle.load(open(filename, "rb"))
    #     logger.debug(type(loaded_model))
    #     result = loaded_model.score(X_test, y_test)

    #     print(result)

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

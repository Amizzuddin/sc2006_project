# import math
# from collections import defaultdict
import numpy as np
# from numpy import unique
# import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.model_selection import train_test_split
import pickle
from loadData import load_data


def train():
    file_path = "Dataset/2017onwards_HDB_resale.csv"
    dataframe = load_data(filepath=file_path)
    # data = pd.read_csv(file_path)

    # dataframe = data.copy()

    # # label encode the categorical values and convert them to numbers
    # le = LabelEncoder()

    # dataframe['town'] = le.fit_transform(dataframe['town'].astype(str))
    # dataframe['flat_type'] = le.fit_transform(
    #     dataframe['flat_type'].astype(str))
    # dataframe['storey_range'] = dataframe['storey_range'].apply(
    #     lambda storey_range: storey_range[:2])
    # dataframe['storey_range'] = le.fit_transform(
    #     dataframe['storey_range'].astype(str))

    # towns = [x for x in dataframe['town'].unique().tolist()]
    # town_dict = {town: i+1 for i, town in enumerate(towns)}
    # dataframe['town'] = dataframe['town'].replace(town_dict, regex=True)

    # flat_type_dict = {'1 ROOM': 1, '2 ROOM': 2, '3 ROOM': 3, '4 ROOM': 4,
    #                   '5 ROOM': 5, 'EXECUTIVE': 6, 'MULTI-GENERATION': 7}
    # dataframe['flat_type'] = dataframe['flat_type'].replace(
    #     flat_type_dict, regex=True)

    # dataframe['remaining_lease'] = dataframe['remaining_lease'].apply(
    #     lambda remaining_lease: remaining_lease[:2])
    # dataframe['remaining_lease'] = dataframe['remaining_lease'].astype(int)

    # # Drop unnecessary columns
    # dataframe = dataframe.drop('month', axis=1)
    # dataframe = dataframe.drop('block', axis=1)
    # dataframe = dataframe.drop('street_name', axis=1)
    # dataframe = dataframe.drop('flat_model', axis=1)

    X = dataframe.drop('resale_price', axis=1)
    y = dataframe['resale_price']
    X = X.values
    y = y.values

    # Splitting Train and Test

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
                                                        random_state=101)

    s_scaler = StandardScaler()
    X_train = s_scaler.fit_transform(X_train.astype(np.float64))
    X_test = s_scaler.transform(X_test.astype(np.float64))

    knn = KNeighborsRegressor(algorithm='brute')

    knn.fit(X_train, y_train)

    # save model
    filename = 'hdbknn.sav'
    scalername = 'scaler.sav'
    pickle.dump(knn, open(filename, 'wb'))
    pickle.dump(s_scaler, open(scalername, 'wb'))

    loaded_model = pickle.load(open(filename, 'rb'))
    result = loaded_model.score(X_test, y_test)

    print(result)

    return result

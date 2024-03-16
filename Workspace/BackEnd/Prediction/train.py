
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.model_selection import train_test_split
import pickle
from Archive.loadData import load_data


def train(dataframe):
    
    dataframe = dataframe.copy()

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



if __name__ == "__main__":
    dataframe = load_data("Workspace/BackEnd/Prediction/Archive/2017onwards_HDB_resale.csv")
    train(dataframe)
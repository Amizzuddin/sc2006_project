import pandas as pd
from sklearn.preprocessing import LabelEncoder


def load_data(filepath: str) -> pd.DataFrame:
    file_path = filepath
    data = pd.read_csv(file_path)

    dataframe = data.copy()

    # label encode the categorical values and convert them to numbers
    le = LabelEncoder()

    dataframe["town"] = le.fit_transform(dataframe["town"].astype(str))
    dataframe["flat_type"] = le.fit_transform(dataframe["flat_type"].astype(str))
    dataframe["storey_range"] = dataframe["storey_range"].apply(
        lambda storey_range: storey_range[:2]
    )
    dataframe["storey_range"] = le.fit_transform(dataframe["storey_range"].astype(int))

    towns = dataframe["town"].unique().tolist()
    town_dict = {town: i + 1 for i, town in enumerate(towns)}
    dataframe["town"] = dataframe["town"].replace(town_dict, regex=True)

    flat_type_dict = {
        "1 ROOM": 1,
        "2 ROOM": 2,
        "3 ROOM": 3,
        "4 ROOM": 4,
        "5 ROOM": 5,
        "EXECUTIVE": 6,
        "MULTI-GENERATION": 7,
    }
    dataframe["flat_type"] = dataframe["flat_type"].replace(flat_type_dict, regex=True)

    dataframe["remaining_lease"] = dataframe["remaining_lease"].apply(
        lambda remaining_lease: remaining_lease[:2]
    )
    dataframe["remaining_lease"] = dataframe["remaining_lease"].astype(int)

    # Drop unnecessary columns
    dataframe = dataframe.drop("month", axis=1)
    dataframe = dataframe.drop("block", axis=1)
    dataframe = dataframe.drop("street_name", axis=1)
    dataframe = dataframe.drop("flat_model", axis=1)
    dataframe = dataframe.drop("lease_commence_date", axis=1)

    return dataframe


# file = "Workspace/BackEnd/DataService/storage/dataset.csv"
file = "Workspace/BackEnd/Prediction/Archive/2017onwards_HDB_resale.csv"

dataframe = load_data(file)
# print(dataframe.head())
# print(dataframe.info())

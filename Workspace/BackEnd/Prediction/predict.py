import math
from collections import defaultdict
import numpy as np
from numpy import unique
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
import pickle

def predictPrice(town, flat_type, storey_range, floor_area_sqm, lease_commence_date):
    input_data = {
        'town': town,
        'flat_type': flat_type,
        'storey_range': storey_range,
        'floor_area_sqm': floor_area_sqm,
        'lease_commense_date': lease_commence_date,
    }

    

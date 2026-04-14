import numpy as np

def add_time_index(df):
    df["TimeIndex"] = np.arange(len(df))
    return df
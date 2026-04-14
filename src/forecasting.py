import numpy as np
from sklearn.linear_model import LinearRegression
import pandas as pd

def forecast_temperature(df):
    X = df[["TimeIndex"]]
    y = df["Temperature"]

    model = LinearRegression()
    model.fit(X, y)

    df["Predicted"] = model.predict(X)

    future = pd.DataFrame({
        "TimeIndex": np.arange(len(df), len(df)+50)
    })

    future_pred = model.predict(future)

    return df, future_pred
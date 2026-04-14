import pandas as pd
import numpy as np

dates = pd.date_range(start="2000-01-01", periods=600, freq="ME")

temperature = 20 + (np.arange(600) * 0.01) + np.sin(np.arange(600)/12)*2 + np.random.normal(0,1,600)

rainfall = 100 + np.sin(np.arange(600)/6)*20 + np.random.normal(0,10,600)

df = pd.DataFrame({
    "Date": dates,
    "Temperature": temperature,
    "Rainfall": rainfall
})

df.to_csv("data/raw/climate_data.csv", index=False)

print("Dataset created successfully")
import pandas as pd

df = pd.read_csv("data/raw/climate_data.csv")

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values("Date")

df.isnull().sum()

df.head()
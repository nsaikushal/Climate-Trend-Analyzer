def detect_anomalies(df):
    mean = df["Temperature"].mean()
    std = df["Temperature"].std()
    df["Anomaly"] = abs(df["Temperature"] - mean) > 2 * std
    return df
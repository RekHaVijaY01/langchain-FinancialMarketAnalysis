import numpy as np

def detect_anomalies(series):
    mean = np.mean(series)
    std = np.std(series)
    anomalies = series[np.abs(series - mean) > 2 * std]
    return anomalies.tolist()

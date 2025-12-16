import numpy as np
from statsmodels.tsa.stattools import adfuller

def hedge_ratio(x, y):
    return np.cov(x, y)[0,1] / np.var(x)

def zscore(series, window=50):
    mean = series.rolling(window).mean()
    std = series.rolling(window).std()
    return (series - mean) / std

def rolling_corr(x, y, window=50):
    return x.rolling(window).corr(y)

def adf_test(series):
    return adfuller(series.dropna())[1]  # p-value

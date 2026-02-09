import numpy as np
from sklearn.ensemble import IsolationForest
import joblib

# ---------------- Z-SCORE ----------------
def zscore_anomaly(series, threshold=3):
    mean = series.mean()
    std = series.std()
    z = (series - mean) / std
    return np.abs(z) > threshold

# ---------------- ISOLATION FOREST ----------------
def load_model():
    return joblib.load("models/isolation_forest.pkl")

def ml_anomaly(df, model):
    preds = model.predict(df[['price', 'volume']])
    return preds == -1

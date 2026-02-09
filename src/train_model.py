import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("data/market_data.csv")

model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

model.fit(df[['price', 'volume']])
joblib.dump(model, "models/isolation_forest.pkl")

print("Model trained and saved")

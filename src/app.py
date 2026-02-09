from flask import Flask, jsonify
from data_loader import load_data
from anomaly_detection import zscore_anomaly, ml_anomaly, load_model
from alert_engine import prioritize_alert

app = Flask(__name__)
model = load_model()

@app.route("/detect")
def detect():
    df = load_data("data/market_data.csv")

    price_z = zscore_anomaly(df['price'])
    volume_z = zscore_anomaly(df['volume'])
    ml_flags = ml_anomaly(df, model)

    alerts = []

    for i in range(len(df)):
        priority = prioritize_alert(
            price_z[i] or volume_z[i],
            ml_flags[i]
        )

        if priority != "LOW":
            alerts.append({
                "timestamp": str(df.iloc[i]['timestamp']),
                "symbol": df.iloc[i]['symbol'],
                "price": df.iloc[i]['price'],
                "volume": df.iloc[i]['volume'],
                "priority": priority
            })

    return jsonify(alerts)

if __name__ == "__main__":
    app.run(debug=True)

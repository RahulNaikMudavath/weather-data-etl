import joblib
import pandas as pd

model = joblib.load(
    "ml/models/weather_model.pkl"
)

def predict_temperature(
    humidity,
    pressure,
    wind_speed,
    latitude,
    longitude
):

    data = pd.DataFrame(
        [[
            humidity,
            pressure,
            wind_speed,
            latitude,
            longitude
        ]],
        columns=[
            "humidity",
            "pressure",
            "wind_speed",
            "latitude",
            "longitude"
        ]
    )

    prediction = model.predict(data)[0]

    return round(prediction, 2)
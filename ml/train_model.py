import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

from database.db_connection import get_engine

engine = get_engine()

query = """
SELECT
    humidity,
    pressure,
    wind_speed,
    latitude,
    longitude,
    temperature
FROM weather_data
WHERE humidity IS NOT NULL
AND pressure IS NOT NULL
AND wind_speed IS NOT NULL
AND latitude IS NOT NULL
AND longitude IS NOT NULL
AND temperature IS NOT NULL
"""

df = pd.read_sql(query, engine)
print("Rows before cleaning:", len(df))

df = df.dropna()

print("Rows after cleaning:", len(df))

X = df[
    [
        "humidity",
        "pressure",
        "wind_speed",
        "latitude",
        "longitude"
    ]
]

y = df["temperature"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

mae = mean_absolute_error(
    y_test,
    predictions
)

print(f"MAE: {mae:.2f}")

joblib.dump(
    model,
    "ml/models/weather_model.pkl"
)

print("Model saved successfully!")
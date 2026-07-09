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
from sqlalchemy import text
from database.db_connection import get_engine


def fetch_weather_data():

    engine = get_engine()

    query = """
    SELECT
        id,
        city,
        country,
        latitude,
        longitude,
        temperature,
        feels_like,
        humidity,
        pressure,
        wind_speed,
        weather_main,
        weather_description,
        recorded_at,
        created_at
    FROM weather_data
    ORDER BY recorded_at DESC
    """

    return pd.read_sql(query, engine)
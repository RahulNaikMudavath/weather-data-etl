from sqlalchemy import text
from database.db_connection import get_engine

def load_weather_data(data):

    engine = get_engine()

    query = text("""
        INSERT INTO weather_data (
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
            recorded_at
        )
        VALUES (
            :city,
            :country,
            :latitude,
            :longitude,
            :temperature,
            :feels_like,
            :humidity,
            :pressure,
            :wind_speed,
            :weather_main,
            :weather_description,
            :recorded_at
        )
    """)

    with engine.begin() as conn:
        conn.execute(query, data)

    print(
        f"Weather data loaded successfully for {data['city']}"
    )
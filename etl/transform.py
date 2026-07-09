import json
import os
from datetime import datetime



def _safe_get(nested, *keys, default=None):
    current = nested
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current


def transform_weather_data(data):
    """Transform raw OpenWeatherMap data into a normalized record."""
    if not isinstance(data, dict):
        raise ValueError("Input data must be a dictionary")

    weather = data.get("weather")
    weather_main = None
    weather_description = None
    if isinstance(weather, list) and weather and isinstance(weather[0], dict):
        weather_main = weather[0].get("main")
        weather_description = weather[0].get("description")

    dt_value = data.get("dt")
    if isinstance(dt_value, (int, float)):
        recorded_at = datetime.utcfromtimestamp(dt_value)
    else:
        recorded_at = datetime.utcnow()

    transformed_data = {
        "city": data.get("name"),
        "country": _safe_get(data, "sys", "country"),
        "latitude": _safe_get(data, "coord", "lat"),
        "longitude": _safe_get(data, "coord", "lon"),
        "temperature": _safe_get(data, "main", "temp"),
        "feels_like": _safe_get(data, "main", "feels_like"),
        "humidity": _safe_get(data, "main", "humidity"),
        "pressure": _safe_get(data, "main", "pressure"),
        "wind_speed": _safe_get(data, "wind", "speed"),
        "weather_main": weather_main,
        "weather_description": weather_description,
        "recorded_at": recorded_at
    }

    output_dir = "data/processed"
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join(output_dir, f"weather_{timestamp}.json")

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(transformed_data, file, default=str, indent=4)

    return transformed_data




def validate_weather_data(data):

    required_fields = [
        "city",
        "country",
        "temperature",
        "humidity"
    ]

    for field in required_fields:
        if data.get(field) is None:
            raise ValueError(
                f"{field} is missing"
            )

    return True
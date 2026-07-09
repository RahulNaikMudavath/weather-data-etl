import requests
import os
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("API_KEY")

def extract_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    response = requests.get(
    url,
    timeout=10
)

    if response.status_code == 200:

        data = response.json()

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        with open(
            f"data/raw/weather_{timestamp}.json",
            "w"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

        return data

    elif response.status_code == 404:

        return None

    else:

        raise Exception(
            f"API Error: {response.status_code}"
        )
from apscheduler.schedulers.blocking import BlockingScheduler

from etl.extract import extract_weather
from etl.transform import transform_weather_data
from etl.load import load_weather_data

scheduler = BlockingScheduler()

CITIES = [
    "Bengaluru",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Chennai",
    "Dubai",
    "London",
    "New York"
]


def run_etl():

    print("Running ETL...")

    for city in CITIES:

        try:

            raw = extract_weather(city)

            transformed = transform_weather_data(raw)

            load_weather_data(transformed)

            print(f"{city} loaded successfully")

        except Exception as e:

            print(f"Error for {city}: {e}")


scheduler.add_job(
    run_etl,
    "interval",
    minutes=30
)

run_etl()

scheduler.start()
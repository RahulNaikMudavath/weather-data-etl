from etl.extract import extract_weather
from etl.transform import transform_weather_data
from etl.validate import validate_weather_data
from etl.load import load_weather_data
from config.logger import logger

try:

    logger.info("ETL Pipeline Started")

    city = input("Enter City Name: ").strip()

    raw_data = extract_weather(city)

    if raw_data is None:
        print("City not found!")
        logger.warning(f"City not found: {city}")

    else:

        clean_data = transform_weather_data(raw_data)

        validate_weather_data(clean_data)

        load_weather_data(clean_data)
        #print(clean_data)
        

        logger.info(
            f"Weather data loaded successfully for {city}"
        )

        print(
            f"Weather data for {city} loaded successfully!"
        )

except Exception as e:

    logger.error(str(e))

    print("Error:", e)
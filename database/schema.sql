-- Weather Data Schema

-- Create weather_data table
CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    city_name VARCHAR(255) NOT NULL,
    country_code VARCHAR(10),
    latitude FLOAT,
    longitude FLOAT,
    temperature FLOAT,
    feels_like FLOAT,
    humidity INT,
    pressure INT,
    weather_condition VARCHAR(100),
    weather_description VARCHAR(255),
    wind_speed FLOAT,
    wind_degree INT,
    cloudiness INT,
    visibility INT,
    precipitation FLOAT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index on city_name and timestamp
CREATE INDEX IF NOT EXISTS idx_city_timestamp ON weather_data(city_name, timestamp);
CREATE INDEX IF NOT EXISTS idx_updated_at ON weather_data(updated_at);

-- Create weather_forecast table
CREATE TABLE IF NOT EXISTS weather_forecast (
    id SERIAL PRIMARY KEY,
    city_name VARCHAR(255) NOT NULL,
    forecast_date DATE NOT NULL,
    temperature_min FLOAT,
    temperature_max FLOAT,
    humidity INT,
    weather_condition VARCHAR(100),
    weather_description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(city_name, forecast_date)
);

CREATE INDEX IF NOT EXISTS idx_forecast_date ON weather_forecast(forecast_date);

# 🌦️ Weather Intelligence ETL Platform

A complete end-to-end Weather Data Engineering and Analytics Platform built using Python, PostgreSQL, Streamlit, and OpenWeatherMap API.

This project automatically extracts weather data from external APIs, transforms and validates the data, stores historical records in PostgreSQL, and provides interactive analytics dashboards, weather forecasting, alerts, and geographical visualization.

---

# 🚀 Features

## Data Engineering (ETL)

* Extract weather data from OpenWeatherMap API
* Transform and clean raw JSON responses
* Validate incoming weather records
* Store processed data in PostgreSQL
* Maintain historical weather records
* Store raw JSON snapshots
* Store processed JSON files
* Logging and monitoring support

## Dashboard Features

* Real-time Weather Dashboard
* Historical Weather Analytics
* Temperature Trend Analysis
* Humidity Trend Analysis
* Weather Distribution Analysis
* City-wise Comparison Dashboard
* Interactive Weather Maps
* Multi-city Tracking

## Forecasting

* 5-Day Weather Forecast
* Temperature Forecast
* Humidity Forecast
* Wind Speed Forecast

## Smart Weather Intelligence

* Heatwave Alerts
* High Wind Alerts
* High Humidity Alerts
* Weather Risk Monitoring

---

# 🏗️ System Architecture

```
OpenWeatherMap API
          │
          ▼
      Extract
          │
          ▼
      Transform
          │
          ▼
      Validate
          │
          ▼
       Load
          │
          ▼
     PostgreSQL
          │
          ▼
     Streamlit UI
          │
 ┌────────┼────────┐
 ▼        ▼        ▼
Analytics Forecast  Maps
```

---

# 🛠️ Technology Stack

| Component             | Technology     |
| --------------------- | -------------- |
| Language              | Python 3.12+   |
| Database              | PostgreSQL     |
| Dashboard             | Streamlit      |
| Visualization         | Plotly         |
| Mapping               | Folium         |
| ORM/DB Layer          | SQLAlchemy     |
| API                   | OpenWeatherMap |
| Environment Variables | Python Dotenv  |
| Data Processing       | Pandas         |

---

# 📁 Project Structure

```
weather-data-etl/
│
├── dashboard/
│   ├── app.py
│   └── db_utils.py
│
├── database/
│   └── db_connection.py
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── forecast.py
│   └── alerts.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── etl.log
│
├── .env
├── requirements.txt
├── main.py
└── README.md
```

---

# ⚙️ Prerequisites

Before running the project, install:

* Python 3.12+
* PostgreSQL
* Git
* pgAdmin (Optional)

---

# 🔧 Installation Guide

## Step 1: Clone Repository

```bash
git clone https://github.com/your-username/weather-data-etl.git

cd weather-data-etl
```

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 OpenWeatherMap API Setup

Create a free account:

https://openweathermap.org/api

Generate an API key.

Create a `.env` file:

```env
API_KEY=YOUR_OPENWEATHER_API_KEY
```

---

# 🗄️ PostgreSQL Setup

Create Database:

```sql
CREATE DATABASE weather_db;
```

Create Table:

```sql
CREATE TABLE weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(100),
    country VARCHAR(20),
    latitude FLOAT,
    longitude FLOAT,
    temperature FLOAT,
    feels_like FLOAT,
    humidity FLOAT,
    pressure FLOAT,
    wind_speed FLOAT,
    weather_main VARCHAR(100),
    weather_description VARCHAR(255),
    recorded_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

# ⚙️ Database Configuration

Update:

```
database/db_connection.py
```

Example:

```python
DB_USER = "postgres"
DB_PASSWORD = "your_password"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "weather_db"
```

---

# ▶️ Running ETL Pipeline

Run:

```bash
python main.py
```

Enter any city:

```text
Bengaluru
London
Tokyo
Dubai
New York
```

The system will:

* Fetch weather data
* Transform records
* Validate data
* Store in PostgreSQL
* Save raw JSON
* Save processed JSON

---

# 📊 Running Dashboard

Run:

```bash
streamlit run dashboard/app.py
```

Dashboard opens:

```
http://localhost:8501
```

---

# 📈 Dashboard Pages

## Dashboard

Displays:

* Total Records
* Cities Tracked
* Average Temperature
* Maximum Temperature
* Temperature Trends
* Humidity Trends
* Weather Distribution

---

## City Analytics

Displays:

* Average Temperature by City
* Average Humidity by City

---

## Weather Map

Displays:

* Interactive World Map
* City Locations
* Weather Markers
* Weather Details

---

## Forecast Analytics

Displays:

* 5-Day Forecast
* Temperature Forecast
* Humidity Forecast
* Wind Forecast
* Smart Weather Alerts

---

## Raw Data

Displays:

* Historical Data
* CSV Export

---

# 🚨 Weather Alert System

Automatically generates:

### Heatwave Alert

Triggered when:

```text
Temperature >= 40°C
```

### High Wind Alert

Triggered when:

```text
Wind Speed >= 15 m/s
```

### High Humidity Alert

Triggered when:

```text
Humidity >= 90%
```

---

# 📂 Data Storage

## Raw Layer

```
data/raw/
```

Stores original API JSON responses.

## Processed Layer

```
data/processed/
```

Stores transformed weather records.

## Database Layer

```
PostgreSQL
```

Stores cleaned historical weather data.

---

# 📜 Logging

Logs are stored in:

```
logs/etl.log
```

Tracks:

* API Calls
* Transformations
* Validation
* Database Loads
* Errors

---

# 🧪 Sample Cities

Try:

```text
Bengaluru
Mumbai
Delhi
Hyderabad
Chennai
London
Tokyo
Singapore
Dubai
Paris
New York
Sydney
```

---

# 🔮 Future Enhancements

* Docker Deployment
* Streamlit Cloud Deployment
* AWS Deployment
* GitHub Actions CI/CD
* Scheduled ETL Jobs
* Weather Comfort Score
* Machine Learning Forecasting
* Weather Recommendation Engine
* Data Warehouse Integration

---

# 👨‍💻 Author

Rahul Naik

B.Tech / CSE Student

Passionate about Data Engineering, AI, Cloud Computing, and Analytics.

---

# ⭐ Support

If you found this project useful:

* Star the repository
* Fork the project
* Create pull requests
* Share feedback

Happy Coding 🚀

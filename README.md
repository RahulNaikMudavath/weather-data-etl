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

* **Python 3.12+** - [Download here](https://www.python.org/downloads/)
* **PostgreSQL** - [Download here](https://www.postgresql.org/download/)
* **Git** - [Download here](https://git-scm.com/)
* **pgAdmin (Optional)** - For database management

---

# 🚀 Quick Start Guide

## Step 1: Clone Repository

```bash
git clone https://github.com/RahulNaikMudavath/weather-data-etl.git
cd weather-data-etl
```

---

## Step 2: Create & Activate Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, your terminal prompt will show `(venv)`.

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs all required packages: pandas, sqlalchemy, streamlit, plotly, folium, etc.

---

## Step 4: Configure OpenWeatherMap API

1. Create a free account at [OpenWeatherMap](https://openweathermap.org/api)
2. Generate an **API Key**
3. Create a `.env` file in the project root directory:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=weather_etl
DB_USER=postgres
DB_PASSWORD=your_password

# API Configuration
API_KEY=your_openweathermap_api_key
API_BASE_URL=https://api.openweathermap.org/data/2.5

# Logging Configuration
LOG_LEVEL=INFO
```

⚠️ **NEVER commit `.env` to git** - It's already in `.gitignore`

---

## Step 5: Setup PostgreSQL Database

### Option A: Using pgAdmin (GUI)

1. Open pgAdmin
2. Create a new database named `weather_etl`
3. Run the SQL from `database/schema.sql`

### Option B: Using Command Line

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE weather_etl;

# Connect to the new database
\c weather_etl

# Run the schema file
\i database/schema.sql

# Exit
\q
```

---

## Step 6: Update Database Configuration (Optional)

Edit `database/db_connection.py` if your PostgreSQL credentials differ:

```python
DB_USER = "postgres"
DB_PASSWORD = "your_password"
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "weather_etl"
```

---

# ▶️ Running the Project

## Option A: Run ETL Pipeline (Data Collection)

Fetch and process weather data:

```bash
python main.py
```

**What happens:**
- Prompts you to enter a city name (e.g., "Bengaluru", "London", "Tokyo")
- Fetches real-time weather from OpenWeatherMap API
- Transforms and validates the data
- Stores in PostgreSQL database
- Saves raw JSON snapshots in `data/raw/`
- Saves processed JSON in `data/processed/`
- Logs all operations in `logs/etl.log`

**Sample cities to try:**
```
Bengaluru, Mumbai, Delhi, Hyderabad, Chennai, 
London, Tokyo, Singapore, Dubai, Paris, New York, Sydney
```

---

## Option B: Run Interactive Dashboard

Launch the Streamlit analytics dashboard:

```bash
streamlit run dashboard/app.py
```

**Dashboard opens at:** `http://localhost:8501`

**Features available:**
- 📊 Real-time Weather Dashboard
- 📈 Historical Analytics & Trends
- 🌍 Interactive Weather Maps
- 🔮 5-Day Forecasts
- 🚨 Weather Alerts

---

## Option C: Run Scheduled ETL (Background Job)

For continuous weather data collection:

```bash
python scheduler.py
```

This runs the ETL pipeline at scheduled intervals.

---

## Option D: Run with Docker

Build and run using Docker Compose:

```bash
docker-compose up --build
```

This containerizes the entire application with PostgreSQL.

---

# 📂 Project Workflow

```
1. Clone Repository
   ↓
2. Setup Virtual Environment
   ↓
3. Install Dependencies (pip install -r requirements.txt)
   ↓
4. Configure .env file
   ↓
5. Setup PostgreSQL Database
   ↓
6. Run: python main.py (collect data)
   OR
   streamlit run dashboard/app.py (view analytics)
```

---

# 🔧 Installation Guide (Detailed)

### For Windows Users

```bash
# 1. Open PowerShell / Command Prompt
# 2. Navigate to project folder
cd D:\aiml related projects\weather-data-etl

# 3. Create virtual environment
python -m venv venv

# 4. Activate virtual environment
venv\Scripts\activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Configure .env file (use Notepad or VS Code)
# Create .env file with your credentials

# 7. Run main.py
python main.py

# 8. Or run dashboard
streamlit run dashboard/app.py
```

### For Linux / macOS Users

```bash
# 1. Open Terminal
# 2. Navigate to project folder
cd weather-data-etl

# 3. Create virtual environment
python3 -m venv venv

# 4. Activate virtual environment
source venv/bin/activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Configure .env file
nano .env
# (Add your credentials)

# 7. Run main.py
python main.py

# 8. Or run dashboard
streamlit run dashboard/app.py
```

---

# 📊 Running Dashboard

Once the ETL pipeline has collected some data:

```bash
streamlit run dashboard/app.py
```

Access the dashboard at: **http://localhost:8501**

---

# 🔑 OpenWeatherMap API Setup

1. Visit: [https://openweathermap.org/api](https://openweathermap.org/api)
2. Click "Sign Up"
3. Create a free account
4. Navigate to "API Keys" section
5. Copy your API key
6. Add to `.env` file:

```env
API_KEY=your_api_key_here
```

---

# 🗄️ PostgreSQL Setup

Create Database:

```sql
CREATE DATABASE weather_etl;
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

Update `database/db_connection.py`:

```python
DB_USER = "postgres"
DB_PASSWORD = "your_password"
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "weather_etl"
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

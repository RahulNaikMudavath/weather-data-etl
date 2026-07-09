import streamlit as st
import pandas as pd
import plotly.express as px
from db_utils import fetch_weather_data
import folium
from streamlit_folium import st_folium
from etl.forecast import get_forecast
from etl.alerts import generate_alerts
from ml.predictor import predict_temperature

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Weather Analytics Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# ==================================================
# LOAD DATA
# ==================================================

df = fetch_weather_data()

if df.empty:
    st.error("No data found in PostgreSQL.")
    st.stop()

df["recorded_at"] = pd.to_datetime(df["recorded_at"])

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("🌦 Navigation")
st.sidebar.subheader("🔍 Search New City")

new_city = st.sidebar.text_input(
    "Enter City Name"
)

if st.sidebar.button("Fetch Weather"):

    try:
        from etl.extract import extract_weather
        from etl.transform import transform_weather_data
        from etl.load import load_weather_data

        if not new_city:
            st.sidebar.warning(
                "Please enter a city name before fetching."
            )
        else:
            raw = extract_weather(new_city)

            if raw:

                transformed = transform_weather_data(raw)

                load_weather_data(transformed)
                df = fetch_weather_data()
                df["recorded_at"] = pd.to_datetime(df["recorded_at"])

                st.sidebar.success(
                    f"{new_city} added successfully!"
                )

            else:

                st.sidebar.error(
                    "City not found"
                )

    except Exception as e:

        st.sidebar.error(str(e))

page = st.sidebar.radio(
    "Select Page",
    [
    "Dashboard",
    "City Analytics",
    "Weather Map",
    "Forecast Analytics",
    "ML Forecast",
    "Raw Data"
    ]
)

# ==================================================
# DASHBOARD PAGE
# ==================================================

if page == "Dashboard":

    st.title("🌦️ Weather Analytics Dashboard")
    st.subheader("📅 Date Range Filter")

    min_date = df["recorded_at"].min().date()
    max_date = df["recorded_at"].max().date()

    start_date = st.date_input(
        "Start Date",
        min_date
    )

    end_date = st.date_input(
        "End Date",
        max_date
    )

    filtered_df = df[
        (df["recorded_at"].dt.date >= start_date)
        &
        (df["recorded_at"].dt.date <= end_date)
    ]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Records",
            len(filtered_df)
        )

    with col2:
        st.metric(
            "Cities Tracked",
            filtered_df["city"].nunique()
        )

    with col3:
        st.metric(
            "Average Temp",
            f"{filtered_df['temperature'].mean():.2f} °C"
        )

    with col4:
        st.metric(
            "Max Temp",
            f"{filtered_df['temperature'].max():.2f} °C"
        )

    st.divider()

    cities = sorted(
        filtered_df["city"]
        .dropna()
        .unique()
    )

    if len(cities) == 0:
        st.warning(
            "No cities available for the selected date range."
        )
        st.stop()

    selected_city = st.selectbox(
        "Select City",
        cities
    )

    city_df = filtered_df[
        filtered_df["city"] == selected_city
    ]

    if city_df.empty:
        st.warning(
            "No records found for the selected city in this date range."
        )
        st.stop()

    latest = city_df.sort_values(
        "recorded_at",
        ascending=False
    ).iloc[0]

    st.subheader("🌤 Current Conditions")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Temperature",
            f"{latest['temperature']} °C"
        )

    with c2:
        st.metric(
            "Humidity",
            f"{latest['humidity']} %"
        )

    with c3:
        st.metric(
            "Wind Speed",
            f"{latest['wind_speed']} m/s"
        )

    with c4:
        st.metric(
            "Condition",
            latest["weather_main"]
        )

    st.divider()

    st.subheader("🌡 Temperature Trend")

    fig1 = px.line(
        city_df,
        x="recorded_at",
        y="temperature",
        markers=True,
        title=f"{selected_city} Temperature Trend"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.subheader("💧 Humidity Trend")

    fig2 = px.line(
        city_df,
        x="recorded_at",
        y="humidity",
        markers=True,
        title=f"{selected_city} Humidity Trend"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.subheader("☁ Weather Distribution")

    weather_counts = (
        city_df["weather_main"]
        .value_counts()
        .reset_index()
    )

    weather_counts.columns = [
        "Weather",
        "Count"
    ]

    fig3 = px.pie(
        weather_counts,
        names="Weather",
        values="Count",
        title=f"{selected_city} Weather Distribution"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.divider()

    st.subheader("📋 Recent Records")

    st.dataframe(
        city_df.sort_values(
            "recorded_at",
            ascending=False
        ),
        use_container_width=True
    )

# ==================================================
# CITY ANALYTICS PAGE
# ==================================================

elif page == "City Analytics":

    st.title("🏙 City Comparison Analytics")

    avg_temp = (
        df.groupby("city")["temperature"]
        .mean()
        .reset_index()
    )

    fig4 = px.bar(
        avg_temp,
        x="city",
        y="temperature",
        title="Average Temperature by City"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    avg_humidity = (
        df.groupby("city")["humidity"]
        .mean()
        .reset_index()
    )

    fig5 = px.bar(
        avg_humidity,
        x="city",
        y="humidity",
        title="Average Humidity by City"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

# ==================================================
# WEATHER MAP PAGE
# ==================================================
elif page == "Weather Map":

    st.title("🌍 Interactive Weather Intelligence Map")

    latest_weather = (
        df.sort_values("recorded_at")
        .groupby("city")
        .tail(1)
    )

    valid_locations = latest_weather.dropna(
        subset=["latitude", "longitude"]
    ).copy()

    valid_locations["latitude"] = valid_locations["latitude"].astype(float)
    valid_locations["longitude"] = valid_locations["longitude"].astype(float)

    if valid_locations.empty:
        st.warning("No valid coordinates available.")
        st.stop()

    selected_city = st.selectbox(
        "🔍 Focus City",
        sorted(valid_locations["city"].unique())
    )

    city_data = valid_locations[
        valid_locations["city"] == selected_city
    ].iloc[0]

    # ==========================
    # WEATHER SUMMARY
    # ==========================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🌡 Temperature",
            f"{city_data['temperature']} °C"
        )

    with col2:
        st.metric(
            "💧 Humidity",
            f"{city_data['humidity']} %"
        )

    with col3:
        st.metric(
            "🌬 Wind Speed",
            f"{city_data['wind_speed']} m/s"
        )

    with col4:
        st.metric(
            "☁ Condition",
            city_data["weather_main"]
        )

    # ==========================
    # MAP
    # ==========================

    map_center = [
        city_data["latitude"],
        city_data["longitude"]
    ]

    m = folium.Map(
        location=map_center,
        zoom_start=11,
        tiles="OpenStreetMap"
    )

    for _, row in valid_locations.iterrows():
        popup_text = f"""
        <b>City:</b> {row['city']}<br>
        <b>Country:</b> {row['country']}<br>
        <b>Temperature:</b> {row['temperature']} °C<br>
        <b>Humidity:</b> {row['humidity']} %<br>
        <b>Pressure:</b> {row['pressure']} hPa<br>
        <b>Wind Speed:</b> {row['wind_speed']} m/s<br>
        <b>Condition:</b> {row['weather_main']}
        """

        is_selected = row["city"] == selected_city

        marker_icon = folium.Icon(
            color="red" if is_selected else "blue",
            icon="star" if is_selected else "cloud"
        )

        folium.Marker(
            location=[row["latitude"], row["longitude"]],
            popup=folium.Popup(popup_text, max_width=300),
            tooltip=(f"⭐ {row['city']}" if is_selected else row["city"]),
            icon=marker_icon
        ).add_to(m)

    st_folium(
        m,
        width=1200,
        height=650
    )

    # ==========================
    # LEADERBOARD
    # ==========================

    st.divider()

    hottest = latest_weather.loc[
        latest_weather["temperature"].idxmax()
    ]

    coldest = latest_weather.loc[
        latest_weather["temperature"].idxmin()
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.success(
            f"🔥 Hottest City: {hottest['city']} ({hottest['temperature']} °C)"
        )

    with col2:
        st.info(
            f"❄ Coldest City: {coldest['city']} ({coldest['temperature']} °C)"
        )

    # ==========================
    # CITY DETAILS
    # ==========================

    st.divider()

    st.subheader("📍 Selected City Details")

    st.write(f"**City:** {city_data['city']}")
    st.write(f"**Country:** {city_data['country']}")
    st.write(f"**Latitude:** {city_data['latitude']}")
    st.write(f"**Longitude:** {city_data['longitude']}")
    st.write(f"**Temperature:** {city_data['temperature']} °C")
    st.write(f"**Humidity:** {city_data['humidity']} %")
    st.write(f"**Pressure:** {city_data['pressure']} hPa")
    st.write(f"**Wind Speed:** {city_data['wind_speed']} m/s")
    st.write(f"**Condition:** {city_data['weather_main']}"
    )

elif page == "Forecast Analytics":

    st.title("📈 5-Day Weather Forecast")

    city = st.selectbox(
        "Select City",
        sorted(df["city"].unique())
    )

    forecast = get_forecast(city)

    if forecast:

        forecast_data = []

        for item in forecast["list"]:

            forecast_data.append({
                "DateTime": item["dt_txt"],
                "Temperature": item["main"]["temp"],
                "Humidity": item["main"]["humidity"],
                "Wind Speed": item["wind"]["speed"]
            })

        forecast_df = pd.DataFrame(
            forecast_data
        )

        st.subheader(
            f"Forecast for {city}"
        )

        fig1 = px.line(
            forecast_df,
            x="DateTime",
            y="Temperature",
            title="Temperature Forecast"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

        fig2 = px.line(
            forecast_df,
            x="DateTime",
            y="Humidity",
            title="Humidity Forecast"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        fig3 = px.line(
            forecast_df,
            x="DateTime",
            y="Wind Speed",
            title="Wind Forecast"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

        st.dataframe(
            forecast_df,
            use_container_width=True
        )

    else:

        st.error(
            "Forecast data unavailable"
        )

elif page == "ML Forecast":

    st.title("🤖 Machine Learning Forecast")

    latest_weather = (
        df.sort_values("recorded_at")
        .groupby("city")
        .tail(1)
    )

    city = st.selectbox(
        "Select City",
        latest_weather["city"].unique()
    )

    city_data = latest_weather[
        latest_weather["city"] == city
    ].iloc[0]

    predicted_temp = predict_temperature(
        city_data["humidity"],
        city_data["pressure"],
        city_data["wind_speed"],
        city_data["latitude"],
        city_data["longitude"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Current Temperature",
            f"{city_data['temperature']} °C"
        )

    with col2:
        st.metric(
            "ML Predicted Temperature",
            f"{predicted_temp} °C"
        )

    with col3:

        diff = round(
            predicted_temp -
            city_data["temperature"],
            2
        )

        st.metric(
            "Difference",
            f"{diff} °C"
        )

    st.success(
        "Model MAE: 3.28 °C"
    )
# ==================================================
# RAW DATA PAGE
# ==================================================

elif page == "Raw Data":

    st.title("📋 Raw Weather Data")

    st.download_button(
        label="⬇ Download CSV",
        data=df.to_csv(index=False),
        file_name="weather_data.csv",
        mime="text/csv"
    )

    st.dataframe(
        df.sort_values(
            "recorded_at",
            ascending=False
        ),
        use_container_width=True
    )
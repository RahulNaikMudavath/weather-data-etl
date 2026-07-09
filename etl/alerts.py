def generate_alerts(forecast_df):

    alerts = []

    max_temp = forecast_df["Temperature"].max()
    max_wind = forecast_df["Wind Speed"].max()
    max_humidity = forecast_df["Humidity"].max()

    if max_temp >= 40:
        alerts.append(
            f"🔥 Heatwave Alert: Temperature may reach {max_temp:.1f}°C"
        )

    if max_wind >= 15:
        alerts.append(
            f"🌪 High Wind Alert: Wind speed may reach {max_wind:.1f} m/s"
        )

    if max_humidity >= 90:
        alerts.append(
            f"🌧 Heavy Humidity Alert: Humidity may reach {max_humidity}%"
        )

    if not alerts:
        alerts.append(
            "✅ No severe weather alerts."
        )

    return alerts
# utils/formatter.py

from datetime import datetime

def format_weather_output(data: dict) -> str:
    """
    Format weather data into a user-friendly CLI output.
    """
    # 🔍 Extracting important fields from API JSON
    city = data.get("name", "Unknown City")
    country = data["sys"].get("country", "")
    temp = data["main"].get("temp", "N/A")
    feels_like = data["main"].get("feels_like", "N/A")
    humidity = data["main"].get("humidity", "N/A")
    pressure = data["main"].get("pressure", "N/A")
    wind_speed = data["wind"].get("speed", "N/A")
    weather_main = data["weather"][0].get("main", "")
    description = data["weather"][0].get("description", "")
    timestamp = datetime.fromtimestamp(data.get("dt", 0)).strftime("%Y-%m-%d %H:%M:%S")

    # 🌤 Create formatted output
    output = f"""
===========================
🌍  Weather in {city}, {country}
===========================
🕒  Time: {timestamp}

🌡  Temperature: {temp}°C
🤗  Feels Like: {feels_like}°C
💧  Humidity: {humidity}%
💨  Wind Speed: {wind_speed} m/s
🎈  Pressure: {pressure} hPa

☁️  Condition: {weather_main} — {description.capitalize()}
===========================
"""
    return output

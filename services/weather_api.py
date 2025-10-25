# services/weather_api.py

import requests
from config.settings import API_KEY, BASE_URL, DEFAULT_UNITS, DEFAULT_LANG

def get_weather_data(city_name: str):
    """
    API call to OpenWeatherMap to get weather data for a given city.
    Returns parsed JSON or None on failure.
    """
    try:
        params = {
            "q": city_name,
            "appid": API_KEY,
            "units": DEFAULT_UNITS,
            "lang": DEFAULT_LANG
        }

        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()  # Raise error for bad status codes

        data = response.json()

        # Agar city galat ho to OpenWeather 'cod' return karta hai 404
        if data.get("cod") != 200:
            print(f"⚠️ City '{city_name}' not found.")
            return None

        return data

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return None

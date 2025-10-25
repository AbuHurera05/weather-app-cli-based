from services.weather_api import get_weather_data
from utils.formatter import format_weather_output

def get_weather_cli(city_name: str):
    """
    CLI handler function — user ke city input ko process karta hai,
    API se data laata hai aur formatted output dikhata hai.
    """
    try:
        print("\nFetching weather data... 🌍")
        weather_data = get_weather_data(city_name)

        if weather_data:
            formatted_output = format_weather_output(weather_data)
            print(formatted_output)
        else:
            print("⚠️ No weather data found. Please check city name.")

    except Exception as e:
        print(f"❌ Error: {e}")

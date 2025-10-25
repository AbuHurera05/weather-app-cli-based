# main.py
from cli.commands import get_weather_cli
from services.location_service import get_current_location

def main():
    print("=== 🌤  Weather App (CLI) ===")
    city = input("Enter city name: ").strip()

    if not city:
        city = get_current_location()
        if not city:
         print("❌ Please enter a valid city name.")
         return
    
    get_weather_cli(city)

if __name__ == "__main__":
    main()

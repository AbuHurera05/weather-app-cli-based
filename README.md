# 🌦️ Weather CLI App (Python)

A simple yet powerful **Command-Line Weather Application** built with Python.  
It fetches real-time weather data using the **OpenWeatherMap API** and displays it in a beautiful, formatted CLI interface.

---

## 🚀 Features

- 🌍 Get live weather details for any city  
- 🧭 Auto-detect your current city using IP (optional)  
- 🌡 Displays temperature, humidity, wind speed, pressure, and condition  
- 🎨 Beautiful and clean CLI output  
- ⚙️ Modular folder structure — easy to expand and maintain  
- 🧪 Ready for unit testing  

---

## 🗂 Folder Structure

weather_app/
│
├── main.py # App entry point
│
├── config/
│ └── settings.py # API key, base URL, units, etc.
│
├── services/
│ ├── weather_api.py # Fetch data from OpenWeather API
│ └── location_service.py # (Optional) Detect user city via IP
│
├── cli/
│ └── commands.py # CLI logic and user interaction
│
├── utils/
│ ├── formatter.py # Formats and styles the output
│ └── helpers.py # Utility functions (unit conversion, etc.)
│
├── data/
│ └── sample_response.json # Test data for offline/demo mode
│
├── tests/
│ └── test_api.py
| └── test_cli.py
| └── test_cli.py
│
├── requirements.txt # Dependencies list
└── README.md # Documentation (this file)

## ⚙️ Installation Guide

### 1️⃣ Clone or Download this Repository
```bash
git clone https://github.com/yourusername/weather-cli-app.git
cd weather-cli-app

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Add Your OpenWeatherMap API Key

Go to OpenWeatherMap API

Copy your API key

Open:

config/settings.py


Replace:

API_KEY = "YOUR_API_KEY_HERE"

4️⃣ Run the App
python main.py

💻 Example Output
=== 🌤  Weather App (CLI) ===
Enter city name: Karachi

Fetching weather data... 🌍

===========================
🌍  Weather in Karachi, PK
===========================
🕒  Time: 2025-10-24 22:15:03

🌡  Temperature: 29.4°C
🤗  Feels Like: 32.0°C
💧  Humidity: 74%
💨  Wind Speed: 4.1 m/s
🎈  Pressure: 1009 hPa

☁️  Condition: Clouds — scattered clouds
===========================

🧠 Technologies Used
Technology	Purpose
Python 3.x	Core programming language
Requests	API calls (OpenWeather, IP Geolocation)
Rich / Colorama	CLI styling
OpenWeatherMap API	Real-time weather data provider
💡 Future Improvements

🧭 Add auto-detection of location when user leaves input blank

🗓 Add 5-day weather forecast

🌈 Add temperature unit switch (°C ↔ °F)

💾 Add caching or offline mode using sample_response.json

🧑‍💻 Add command flags (python main.py --city London) using Typer / argparse

🤝 Contribution

Pull requests are welcome!
If you’d like to improve formatting or add new features, fork the repo and submit a PR.

📜 License

This project is open-source and available under the MIT License.

🌟 Created with ❤️ by Abu Hurera

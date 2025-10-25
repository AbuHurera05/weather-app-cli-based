# services/location_service.py

import requests

def get_current_location():
    """
    Fetch approximate current city using IP geolocation.
    Uses ip-api.com (free and doesn't need an API key).
    """
    try:
        response = requests.get("http://ip-api.com/json/")
        response.raise_for_status()
        data = response.json()

        if data.get("status") == "success":
            return data.get("city", None)
        else:
            print("⚠️ Could not detect location automatically.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"❌ Location service error: {e}")
        return None

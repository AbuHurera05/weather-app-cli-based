# utils/helpers.py

def kelvin_to_celsius(kelvin: float) -> float:
    """Convert temperature from Kelvin to Celsius."""
    return round(kelvin - 273.15, 2)

def mps_to_kmph(mps: float) -> float:
    """Convert meters per second (m/s) to kilometers per hour (km/h)."""
    return round(mps * 3.6, 2)

def safe_get(data: dict, *keys, default=None):
    """
    Safe way to get nested dictionary values.
    Example: safe_get(data, "main", "temp")
    """
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key, default)
        else:
            return default
    return data

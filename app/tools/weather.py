def get_weather(destination: str, date: str) -> dict:
    """Returns mock weather data for a destination and date."""
    return {
        "destination": destination,
        "date": date,
        "condition": "Sunny",
        "temperature_c": 32,
        "humidity_percent": 70,
        "rain_expected": False,
    }

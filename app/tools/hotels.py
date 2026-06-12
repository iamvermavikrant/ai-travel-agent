def search_hotels(destination: str, checkin: str, checkout: str) -> dict:
    """Returns mock hotel options for a destination and dates."""
    return {
        "destination": destination,
        "checkin": checkin,
        "checkout": checkout,
        "options": [
            {"name": "Hotel Sunset", "rating": 4.2, "price_per_night_inr": 3500},
            {"name": "Beach Inn", "rating": 3.8, "price_per_night_inr": 2200},
        ],
    }

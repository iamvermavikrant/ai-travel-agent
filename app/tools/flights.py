def search_flights(origin: str, destination: str, date: str) -> dict:
    """Returns mock flight options for a route and date."""
    return {
        "origin": origin,
        "destination": destination,
        "date": date,
        "options": [
            {"flight": "AI-101", "departure": "06:00", "price_inr": 5500, "class": "Economy"},
            {"flight": "6E-202", "departure": "14:30", "price_inr": 4800, "class": "Economy"},
        ],
    }

from app.tools.weather import get_weather
from app.tools.flights import search_flights
from app.tools.hotels import search_hotels

TOOLS = {
    "get_weather": get_weather,
    "search_flights": search_flights,
    "search_hotels": search_hotels,
}

def run_agent(user_input: str) -> str:
    """
    Placeholder agent loop.
    Currently echoes the user input and lists available tools.
    Will be replaced with LLM-driven tool selection.
    """
    tool_names = list(TOOLS.keys())
    return (
        f"User asked: '{user_input}'\n"
        f"Available tools: {tool_names}\n"
        f"(LLM tool selection not yet wired up)"
    )

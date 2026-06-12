from app.tools.weather import get_weather
from app.tools.flights import search_flights
from app.tools.hotels import search_hotels

TOOLS = {
    "get_weather": get_weather,
    "search_flights": search_flights,
    "search_hotels": search_hotels,
}


def mock_llm_select_tool(user_input: str) -> dict:
    """
    Simulates what an LLM would return: a tool name and extracted arguments.
    Keyword matching stands in for real LLM intent detection.
    """
    text = user_input.lower()

    if any(word in text for word in ["weather", "rain", "umbrella", "temperature", "climate"]):
        return {
            "tool": "get_weather",
            "args": {"destination": "Goa", "date": "2026-06-20"},
        }

    if any(word in text for word in ["flight", "fly", "airline", "ticket"]):
        return {
            "tool": "search_flights",
            "args": {"origin": "Delhi", "destination": "Goa", "date": "2026-06-20"},
        }

    if any(word in text for word in ["hotel", "stay", "accommodation", "room"]):
        return {
            "tool": "search_hotels",
            "args": {"destination": "Goa", "checkin": "2026-06-20", "checkout": "2026-06-25"},
        }

    return {"tool": None, "args": {}}


def run_agent(user_input: str) -> str:
    selection = mock_llm_select_tool(user_input)
    tool_name = selection["tool"]

    if tool_name is None:
        return "I could not determine which tool to use for your request."

    tool_fn = TOOLS[tool_name]
    result = tool_fn(**selection["args"])

    return (
        f"[Tool selected: {tool_name}]\n"
        f"[Args: {selection['args']}]\n"
        f"[Result: {result}]"
    )

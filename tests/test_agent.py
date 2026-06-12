from app.agent import run_agent, mock_llm_select_tool


class TestToolSelection:

    def test_weather_keywords(self):
        for query in ["Will it rain in Goa?", "What is the temperature?", "Should I carry an umbrella?"]:
            result = mock_llm_select_tool(query)
            assert result["tool"] == "get_weather", f"Expected get_weather for: {query}"

    def test_flight_keywords(self):
        for query in ["Find me a flight to Goa", "Book an airline ticket", "I want to fly to Goa"]:
            result = mock_llm_select_tool(query)
            assert result["tool"] == "search_flights", f"Expected search_flights for: {query}"

    def test_hotel_keywords(self):
        for query in ["Show me hotels in Goa", "I need accommodation", "Find a room in Goa"]:
            result = mock_llm_select_tool(query)
            assert result["tool"] == "search_hotels", f"Expected search_hotels for: {query}"

    def test_unknown_query_returns_no_tool(self):
        result = mock_llm_select_tool("What should I do in Goa?")
        assert result["tool"] is None


class TestAgentResponse:

    def test_weather_response_contains_tool_name(self):
        response = run_agent("Will it rain?")
        assert "get_weather" in response

    def test_flight_response_contains_result(self):
        response = run_agent("Find me a flight")
        assert "search_flights" in response
        assert "AI-101" in response

    def test_hotel_response_contains_result(self):
        response = run_agent("Show me hotels")
        assert "search_hotels" in response
        assert "Hotel Sunset" in response

    def test_unknown_query_returns_fallback_message(self):
        response = run_agent("What should I do in Goa?")
        assert "could not determine" in response.lower()

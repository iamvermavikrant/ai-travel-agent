# Interview Walkthrough

This document is your interview script. Each section answers the questions a Principal/Architect interviewer will ask about this system. Fill in new sections as you build each component.

---

## Tools

### Weather Tool

| | |
|---|---|
| **What is it?** | A function that returns weather information for a given destination and date. |
| **Why does it exist?** | The agent cannot answer weather-related travel questions on its own. It delegates to this tool to get structured data it can reason over. |
| **Inputs** | `destination` (string), `date` (string in YYYY-MM-DD format) |
| **Outputs** | Dictionary with condition, temperature, humidity, and whether rain is expected |
| **Failure Modes** | Invalid destination, unsupported date range, tool returns empty or malformed data, network timeout (when using a real API) |
| **Test Strategy** | Call the function directly with known inputs and assert the output structure. Test edge cases: empty destination, past date, far future date. |

### Flights Tool

| | |
|---|---|
| **What is it?** | A function that returns available flight options for a given route and date. |
| **Why does it exist?** | Flight search requires structured query parameters (origin, destination, date) and returns structured results. The agent cannot produce this from LLM knowledge alone — real-time data requires a dedicated tool. |
| **Inputs** | `origin` (string), `destination` (string), `date` (string in YYYY-MM-DD format) |
| **Outputs** | Dictionary with a list of flight options, each containing flight number, departure time, price, and class |
| **Failure Modes** | No flights available for the route, invalid airport code, date in the past, tool returns empty options list |
| **Test Strategy** | Assert output contains an `options` key. Assert each option has required fields. Test with a route that returns no results. |

### Hotels Tool

| | |
|---|---|
| **What is it?** | A function that returns available hotel options for a destination and date range. |
| **Why does it exist?** | Hotel availability is dynamic and structured. The LLM cannot know current availability or pricing — this tool provides that data. |
| **Inputs** | `destination` (string), `checkin` (string), `checkout` (string) |
| **Outputs** | Dictionary with a list of hotel options, each containing name, rating, and price per night |
| **Failure Modes** | No hotels available, checkout before checkin, missing destination, tool returns stale pricing |
| **Test Strategy** | Assert output contains an `options` key. Assert checkin < checkout validation. Test with destination that returns empty results. |

---

## Agent

| | |
|---|---|
| **What is it?** | The central coordinator that receives user input, selects the right tool, executes it, and returns the result. It is the brain of the system. |
| **Why does it exist?** | Without an agent, the user would need to know which tool to call and how to call it. The agent abstracts that — the user just asks a question in natural language. |
| **Inputs** | Free-text natural language string from the user |
| **Outputs** | A string response that includes which tool was selected, what arguments were passed, and what the tool returned |
| **Failure Modes** | Wrong tool selected for the query, no tool selected when one should be, tool executes but returns bad data, unhandled exception inside a tool |
| **Test Strategy** | Two levels: (1) Unit — test `mock_llm_select_tool()` in isolation to verify keyword→tool mapping. (2) Integration — test `run_agent()` end to end to verify the full flow including tool execution and response format. Test the fallback case where no tool matches. |

### Interview Questions You Should Be Able to Answer

**Q: How does the agent decide which tool to call?**
> Right now it uses keyword matching in `mock_llm_select_tool()`. In production this is replaced by an LLM that receives the user query and a list of tool definitions, then returns a structured tool call with name and arguments. This is called function calling or tool use.

**Q: What happens if the user asks something the agent cannot handle?**
> The agent returns a fallback message: "I could not determine which tool to use." In production you would also log this as an unhandled intent for monitoring and improvement.

**Q: How did you test the agent?**
> Two test classes in `tests/test_agent.py`. `TestToolSelection` tests the decision layer in isolation — does the right tool get selected for each input type. `TestAgentResponse` tests the full pipeline — does the agent return the correct data when run end to end. This separation matters because if a test fails, you immediately know whether the problem is in tool selection or tool execution.

**Q: What is the difference between unit and integration testing here?**
> Unit test: call `mock_llm_select_tool("Will it rain?")` and assert `tool == "get_weather"`. No tool is executed. Integration test: call `run_agent("Will it rain?")` and assert the response contains actual weather data. The integration test catches issues like wrong argument names passed to the tool, which the unit test would miss.

---

## Planner (to be added)

| | |
|---|---|
| **What is it?** | |
| **Why does it exist?** | |
| **Inputs** | |
| **Outputs** | |
| **Failure Modes** | |
| **Test Strategy** | |

---

## Memory (to be added)

| | |
|---|---|
| **What is it?** | |
| **Why does it exist?** | |
| **Inputs** | |
| **Outputs** | |
| **Failure Modes** | |
| **Test Strategy** | |

---

## Observability (to be added)

| | |
|---|---|
| **What is it?** | |
| **Why does it exist?** | |
| **Inputs** | |
| **Outputs** | |
| **Failure Modes** | |
| **Test Strategy** | |

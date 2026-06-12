# Architecture

## Overview

```
User
 ↓
Agent (app/agent.py)
 ↓
Planner (to be added)
 ↓
Tool Selection
 ↓
Tool Execution
 ├── Weather Tool (app/tools/weather.py)
 ├── Flights Tool (app/tools/flights.py)
 └── Hotels Tool  (app/tools/hotels.py)
 ↓
Response
```

## Components

### Agent (`app/agent.py`)
Entry point for all user requests. Receives natural language input and coordinates tool selection and execution.

### Tools (`app/tools/`)
Each tool is a standalone function with a clear input/output contract. Tools use mock data for now and will be replaced with real APIs.

| Tool | Input | Output |
|------|-------|--------|
| get_weather | destination, date | weather conditions |
| search_flights | origin, destination, date | list of flight options |
| search_hotels | destination, checkin, checkout | list of hotel options |

### Main (`app/main.py`)
CLI loop for interacting with the agent locally during development.

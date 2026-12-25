# Agno Search and Weather Agent

A command-line AI agent built with [Agno](https://docs.agno.com). It has two tools:

| Tool | Source | API key |
|---|---|---|
| Web search | DuckDuckGo via `ddgs` | Not needed |
| `get_weather` | Open-Meteo | Not needed |

The language model is Google `gemini-3.5-flash-lite`. It needs a Gemini API key from
[Google AI Studio](https://aistudio.google.com/apikey). Check current pricing and free-tier limits there.

## Structure

    agno-weather-agent/
    ├── agent.py            # agent definition and CLI
    ├── tools/weather.py    # weather tool
    ├── tests/test_weather.py
    ├── requirements.txt
    └── .env.example

## Setup

Requires Python 3.10 or newer.

macOS / Linux:

    cd agno-weather-agent
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env

Windows (PowerShell):

    cd agno-weather-agent
    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env

Then edit `.env` and set `GOOGLE_API_KEY`.

## Run

Interactive chat:

    python agent.py

Single question:

    python agent.py "What's the weather in Hyderabad for the next 3 days?"

More prompts to try:

- "What are today's top AI news stories?"
- "I'm visiting Goa this weekend. What's the weather and what events are on?"

## Test

The tests mock the network, so they need no key or internet:

    python -m pytest

## How it works

1. Your question goes to the model along with the tool descriptions.
2. The model picks a tool. Agno builds the schema from the function's type hints and docstring.
3. The tool runs, and the model writes an answer from the result.
4. The last 5 exchanges are kept as context. History is stored in `agent.db`.

## Add your own tool

Write a typed function with a clear docstring and add it to `tools=[...]` in `agent.py`.

## Use a different model

Change `GEMINI_MODEL` in `.env`. For another provider, install its SDK and replace
`Gemini` with the matching Agno model class, and update the key check in `main()`.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Activate the virtual environment and reinstall requirements |
| API key or permission error | Check `GOOGLE_API_KEY` in `.env` |
| 429 quota error | Wait and retry, or check your limits in AI Studio |
| Model not found | Set `GEMINI_MODEL` to a model your account can use |
| DuckDuckGo rate limit or timeout | Wait and retry; upgrade with `pip install -U ddgs` |
| City not found | Use the city name only, without state or country |

## Limits

- Open-Meteo's free endpoint is for non-commercial use; check its terms before shipping.
- If several cities share a name, the first match is used. Check the country in the answer.
- DuckDuckGo access is unofficial and can be rate limited.


USERINTERFACE

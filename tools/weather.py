"""Weather tool backed by the free Open-Meteo API (no API key needed)."""
import json

import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT = 10


def get_weather(city: str, days: int = 3) -> str:
    """Get current weather and a daily forecast for a city.

    Args:
        city: City name only, e.g. "Hyderabad" or "London".
        days: Number of forecast days, 1 to 7.

    Returns:
        JSON string with location, current conditions, daily forecast and units,
        or an "error" field if the lookup fails.
    """
    try:
        days = max(1, min(int(days), 7))
        geo = requests.get(GEOCODE_URL, params={"name": city, "count": 1}, timeout=TIMEOUT)
        geo.raise_for_status()
        results = geo.json().get("results")
        if not results:
            return json.dumps({"error": f"City not found: {city}"})
        place = results[0]

        res = requests.get(
            FORECAST_URL,
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,"
                           "precipitation,weather_code,wind_speed_10m",
                "daily": "weather_code,temperature_2m_max,temperature_2m_min,"
                         "precipitation_probability_max",
                "forecast_days": days,
                "timezone": "auto",
            },
            timeout=TIMEOUT,
        )
        res.raise_for_status()
        data = res.json()
        return json.dumps({
            "location": {k: place.get(k) for k in ("name", "admin1", "country")},
            "current": data.get("current"),
            "current_units": data.get("current_units"),
            "daily": data.get("daily"),
            "daily_units": data.get("daily_units"),
        })
    except (requests.RequestException, ValueError, KeyError) as exc:
        return json.dumps({"error": f"Weather service failed: {exc}"})

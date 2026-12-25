import json
from unittest.mock import MagicMock, patch

from tools.weather import get_weather


def reply(payload):
    mock = MagicMock()
    mock.json.return_value = payload
    return mock


@patch("tools.weather.requests.get")
def test_success(get):
    get.side_effect = [
        reply({"results": [{"name": "Pune", "latitude": 18.5, "longitude": 73.9}]}),
        reply({"current": {"temperature_2m": 25}}),
    ]
    out = json.loads(get_weather("Pune", days=20))
    assert out["current"]["temperature_2m"] == 25
    assert get.call_args.kwargs["params"]["forecast_days"] == 7


@patch("tools.weather.requests.get")
def test_unknown_city(get):
    get.return_value = reply({})
    assert "error" in json.loads(get_weather("Nowhere"))

import json
from unittest.mock import patch, MagicMock
from wheather.api import detect_location, fetch_forecast


def _mock_ip_response():
    return {
        "status": "success",
        "city": "Sao Paulo",
        "countryCode": "BR",
        "lat": -23.5505,
        "lon": -46.6333,
    }


def _mock_forecast_response():
    return {
        "hourly": {
            "time": [
                "2026-04-07T13:00", "2026-04-07T14:00",
                "2026-04-07T15:00", "2026-04-07T16:00",
                "2026-04-07T17:00", "2026-04-07T18:00",
            ],
            "temperature_2m": [22.0, 25.0, 23.0, 21.0, 24.0, 23.0],
            "weather_code": [61, 0, 2, 61, 0, 0],
            "precipitation_probability": [80, 5, 30, 75, 10, 5],
        }
    }


@patch("wheather.api.requests.get")
def test_detect_location_success(mock_get):
    mock_resp = MagicMock()
    mock_resp.json.return_value = _mock_ip_response()
    mock_resp.raise_for_status = MagicMock()
    mock_get.return_value = mock_resp

    loc = detect_location()
    assert loc["city"] == "Sao Paulo"
    assert loc["country"] == "BR"
    assert loc["lat"] == -23.5505
    assert loc["lon"] == -46.6333


@patch("wheather.api.requests.get")
def test_detect_location_failure_returns_none(mock_get):
    mock_get.side_effect = Exception("offline")
    loc = detect_location()
    assert loc is None


@patch("wheather.api.requests.get")
def test_fetch_forecast_success(mock_get):
    mock_resp = MagicMock()
    mock_resp.json.return_value = _mock_forecast_response()
    mock_resp.raise_for_status = MagicMock()
    mock_get.return_value = mock_resp

    data = fetch_forecast(-23.5505, -46.6333)
    assert "hourly" in data
    assert len(data["hourly"]["time"]) == 6


@patch("wheather.api.requests.get")
def test_fetch_forecast_failure_returns_none(mock_get):
    mock_get.side_effect = Exception("timeout")
    data = fetch_forecast(-23.5505, -46.6333)
    assert data is None

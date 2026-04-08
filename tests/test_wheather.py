from unittest.mock import patch, MagicMock
from wheather.wheather import run


def _mock_location():
    return {"city": "Sao Paulo", "country": "BR", "lat": -23.55, "lon": -46.63}


def _mock_forecast():
    return {
        "hourly": {
            "time": [
                "2026-04-07T13:00", "2026-04-07T14:00",
                "2026-04-07T15:00", "2026-04-07T16:00",
                "2026-04-07T17:00", "2026-04-07T18:00",
                "2026-04-07T19:00", "2026-04-07T20:00",
            ],
            "temperature_2m": [22.0, 25.0, 23.0, 21.0, 24.0, 23.0, 20.0, 19.0],
            "weather_code": [61, 0, 2, 61, 0, 0, 3, 0],
            "precipitation_probability": [80, 5, 30, 75, 10, 5, 40, 0],
        }
    }


@patch("wheather.wheather.fetch_forecast", return_value=_mock_forecast())
@patch("wheather.wheather.load_encrypted", return_value=_mock_location())
@patch("wheather.wheather.save_cache")
@patch("wheather.wheather.print")
def test_run_online_with_cached_location(mock_print, mock_save, mock_load, mock_fetch):
    run(["--no-color"])
    mock_print.assert_called_once()
    output = mock_print.call_args[0][0]
    assert "Sao Paulo" in output


@patch("wheather.wheather.fetch_forecast", return_value=None)
@patch("wheather.wheather.load_encrypted", return_value=_mock_location())
@patch("wheather.wheather.load_cache")
@patch("wheather.wheather.print")
def test_run_offline_with_cache(mock_print, mock_load_cache, mock_load_loc, mock_fetch):
    mock_load_cache.return_value = {
        "forecast": _mock_forecast(),
        "location": _mock_location(),
        "saved_at": "07/04 13:00",
    }
    run(["--no-color"])
    output = mock_print.call_args[0][0]
    assert "OFFLINE" in output


@patch("wheather.wheather.fetch_forecast", return_value=None)
@patch("wheather.wheather.load_encrypted", return_value=_mock_location())
@patch("wheather.wheather.load_cache", return_value=None)
@patch("wheather.wheather.print")
def test_run_offline_no_cache(mock_print, mock_load_cache, mock_load_loc, mock_fetch):
    run(["--no-color"])
    output = mock_print.call_args[0][0]
    assert "Sem dados" in output


@patch("wheather.wheather.detect_location", return_value=_mock_location())
@patch("wheather.wheather.fetch_forecast", return_value=_mock_forecast())
@patch("wheather.wheather.load_encrypted", return_value=None)
@patch("wheather.wheather.save_encrypted")
@patch("wheather.wheather.save_cache")
@patch("wheather.wheather.print")
def test_run_first_time_detects_location(mock_print, mock_save_cache, mock_save_enc, mock_load, mock_fetch, mock_detect):
    run(["--no-color"])
    mock_detect.assert_called_once()
    mock_save_enc.assert_called_once()

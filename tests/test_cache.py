import tempfile
import os
from datetime import datetime
from unittest.mock import patch
from wheather.cache import save_cache, load_cache


def test_save_and_load_cache():
    with tempfile.TemporaryDirectory() as tmpdir:
        cache_path = os.path.join(tmpdir, "cache.enc")
        forecast = {"hourly": {"time": ["2026-04-07T13:00"], "temperature_2m": [22.0]}}
        location = {"city": "Sao Paulo", "country": "BR"}

        with patch("wheather.cache.get_cache_path", return_value=cache_path):
            save_cache(forecast, location)
            result = load_cache()

        assert result is not None
        assert result["forecast"] == forecast
        assert result["location"] == location
        assert "saved_at" in result


def test_load_cache_missing_returns_none():
    with patch("wheather.cache.get_cache_path", return_value="/tmp/nao_existe_wt.enc"):
        result = load_cache()
    assert result is None

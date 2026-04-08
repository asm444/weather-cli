from wheather.display import format_output, colorize
from wheather.weather_codes import WeatherType


def test_colorize_wraps_with_ansi():
    result = colorize("hello", "33")
    assert result == "\033[33mhello\033[0m"


def test_colorize_no_color():
    result = colorize("hello", "33", no_color=True)
    assert result == "hello"


def test_format_output_returns_string():
    location = {"city": "Sao Paulo", "country": "BR"}
    hourly_data = [
        {"hour": "Agora", "temp": 22.0, "code": 61, "precip": 80},
        {"hour": "14h", "temp": 25.0, "code": 0, "precip": 5},
        {"hour": "15h", "temp": 23.0, "code": 2, "precip": 30},
    ]
    result = format_output(location, hourly_data, no_color=True)
    assert isinstance(result, str)
    assert "Sao Paulo" in result
    assert "22" in result


def test_format_output_offline_banner():
    location = {"city": "Sao Paulo", "country": "BR"}
    hourly_data = [
        {"hour": "Agora", "temp": 22.0, "code": 61, "precip": 80},
    ]
    result = format_output(location, hourly_data, no_color=True, offline_time="07/04 13:00")
    assert "OFFLINE" in result
    assert "07/04 13:00" in result


def test_format_output_with_colors():
    location = {"city": "Test", "country": "XX"}
    hourly_data = [
        {"hour": "Agora", "temp": 30.0, "code": 0, "precip": 0},
    ]
    result = format_output(location, hourly_data, no_color=False)
    assert "\033[" in result

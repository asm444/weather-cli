from wheather.weather_codes import get_weather_info, get_ascii_art, WeatherType


def test_clear_sky():
    info = get_weather_info(0, is_night=False)
    assert info["type"] == WeatherType.CLEAR
    assert info["description"] == "Ceu limpo"
    assert info["color"] == "33"


def test_rain():
    info = get_weather_info(63, is_night=False)
    assert info["type"] == WeatherType.RAIN
    assert "Chuva" in info["description"]


def test_thunderstorm():
    info = get_weather_info(95, is_night=False)
    assert info["type"] == WeatherType.THUNDER


def test_night_clear():
    info = get_weather_info(0, is_night=True)
    assert info["type"] == WeatherType.NIGHT_CLEAR
    assert info["color"] == "36"


def test_unknown_code_defaults_to_cloudy():
    info = get_weather_info(999, is_night=False)
    assert info["type"] == WeatherType.CLOUDY


def test_ascii_art_returns_lines():
    art = get_ascii_art(WeatherType.CLEAR)
    assert isinstance(art, list)
    assert len(art) > 0
    assert all(isinstance(line, str) for line in art)


def test_all_types_have_ascii_art():
    for wtype in WeatherType:
        art = get_ascii_art(wtype)
        assert len(art) > 0, f"Faltando ASCII art para {wtype}"

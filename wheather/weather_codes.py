from enum import Enum


class WeatherType(Enum):
    CLEAR = "clear"
    PARTLY_CLOUDY = "partly_cloudy"
    CLOUDY = "cloudy"
    FOG = "fog"
    DRIZZLE = "drizzle"
    RAIN = "rain"
    SNOW = "snow"
    SHOWERS = "showers"
    THUNDER = "thunder"
    NIGHT_CLEAR = "night_clear"


_WMO_MAP: dict[int, tuple[WeatherType, str]] = {
    0: (WeatherType.CLEAR, "Ceu limpo"),
    1: (WeatherType.PARTLY_CLOUDY, "Parcialmente limpo"),
    2: (WeatherType.PARTLY_CLOUDY, "Parcialmente nublado"),
    3: (WeatherType.CLOUDY, "Nublado"),
    45: (WeatherType.FOG, "Nevoa"),
    48: (WeatherType.FOG, "Nevoa densa"),
    51: (WeatherType.DRIZZLE, "Garoa leve"),
    53: (WeatherType.DRIZZLE, "Garoa"),
    55: (WeatherType.DRIZZLE, "Garoa forte"),
    61: (WeatherType.RAIN, "Chuva leve"),
    63: (WeatherType.RAIN, "Chuva"),
    65: (WeatherType.RAIN, "Chuva forte"),
    71: (WeatherType.SNOW, "Neve leve"),
    73: (WeatherType.SNOW, "Neve"),
    75: (WeatherType.SNOW, "Neve forte"),
    80: (WeatherType.SHOWERS, "Pancadas leves"),
    81: (WeatherType.SHOWERS, "Pancadas"),
    82: (WeatherType.SHOWERS, "Pancadas fortes"),
    95: (WeatherType.THUNDER, "Trovoada"),
    96: (WeatherType.THUNDER, "Trovoada com granizo"),
    99: (WeatherType.THUNDER, "Trovoada forte"),
}

_COLOR_MAP: dict[WeatherType, str] = {
    WeatherType.CLEAR: "33",
    WeatherType.PARTLY_CLOUDY: "33",
    WeatherType.CLOUDY: "37",
    WeatherType.FOG: "37",
    WeatherType.DRIZZLE: "34",
    WeatherType.RAIN: "34",
    WeatherType.SNOW: "97",
    WeatherType.SHOWERS: "34",
    WeatherType.THUNDER: "35",
    WeatherType.NIGHT_CLEAR: "36",
}

_ASCII_ART: dict[WeatherType, list[str]] = {
    WeatherType.CLEAR: [
        r"    \   /    ",
        r"     .-.     ",
        r"  ― (   ) ―  ",
        r"     `-'     ",
        r"    /   \    ",
    ],
    WeatherType.PARTLY_CLOUDY: [
        r"   \  /      ",
        r" _ /"".--. ",
        r"   \_(   ).  ",
        r"   /(___(__) ",
        r"             ",
    ],
    WeatherType.CLOUDY: [
        r"             ",
        r"     .--.    ",
        r"  .-(    ).  ",
        r" (___.__)__) ",
        r"             ",
    ],
    WeatherType.FOG: [
        r"             ",
        r" _ - _ - _ - ",
        r"  _ - _ - _  ",
        r" _ - _ - _ - ",
        r"             ",
    ],
    WeatherType.DRIZZLE: [
        r"     .--.    ",
        r"  .-(    ).  ",
        r" (___.__)__) ",
        r"  ,  ,  ,    ",
        r"             ",
    ],
    WeatherType.RAIN: [
        r"     .--.    ",
        r"  .-(    ).  ",
        r" (___.__)__) ",
        r" /  /  /  /  ",
        r"/  /  /  /   ",
    ],
    WeatherType.SNOW: [
        r"     .--.    ",
        r"  .-(    ).  ",
        r" (___.__)__) ",
        r"  *  *  *    ",
        r" *  *  *     ",
    ],
    WeatherType.SHOWERS: [
        r"     .--.    ",
        r"  .-(    ).  ",
        r" (___.__)__) ",
        r" / / ,/ /    ",
        r"  / ,/ /     ",
    ],
    WeatherType.THUNDER: [
        r"     .--.    ",
        r"  .-(    ).  ",
        r" (___.__)__) ",
        r"   /_/ /_/   ",
        r"    ⚡  ⚡    ",
    ],
    WeatherType.NIGHT_CLEAR: [
        r"      *  .   ",
        r"   .  *      ",
        r"      ☾      ",
        r"  *      .   ",
        r"     .    *  ",
    ],
}


def get_weather_info(wmo_code: int, is_night: bool = False) -> dict:
    if wmo_code in _WMO_MAP:
        wtype, desc = _WMO_MAP[wmo_code]
    else:
        wtype, desc = WeatherType.CLOUDY, "Nublado"

    if is_night and wtype == WeatherType.CLEAR:
        wtype = WeatherType.NIGHT_CLEAR

    return {
        "type": wtype,
        "description": desc,
        "color": _COLOR_MAP[wtype],
    }


def get_ascii_art(weather_type: WeatherType) -> list[str]:
    return _ASCII_ART.get(weather_type, _ASCII_ART[WeatherType.CLOUDY])

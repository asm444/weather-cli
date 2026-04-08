from wheather.weather_codes import get_weather_info, get_ascii_art


def colorize(text: str, color_code: str, no_color: bool = False) -> str:
    if no_color:
        return text
    return f"\033[{color_code}m{text}\033[0m"


def _is_night_hour(hour_str: str) -> bool:
    if hour_str == "Agora":
        from datetime import datetime
        h = datetime.now().hour
    else:
        h = int(hour_str.replace("h", ""))
    return h >= 18 or h < 6


def _format_hourly_line(entry: dict, no_color: bool) -> str:
    is_night = _is_night_hour(entry["hour"])
    info = get_weather_info(entry["code"], is_night=is_night)
    desc = info["description"]
    color = info["color"]

    hour_str = f"{entry['hour']}:".ljust(7)
    desc_str = desc.ljust(14)
    temp_str = f"{entry['temp']:.0f}°C".rjust(5)
    precip_str = f"{entry['precip']}%"

    line = f"{hour_str}{desc_str}{temp_str}  {precip_str}"
    return colorize(line, color, no_color)


def format_output(
    location: dict,
    hourly_data: list[dict],
    no_color: bool = False,
    offline_time: str | None = None,
) -> str:
    if not hourly_data:
        return "Sem dados disponiveis — execute com conexao primeiro"

    current = hourly_data[0]
    is_night = _is_night_hour(current["hour"])
    info = get_weather_info(current["code"], is_night=is_night)
    art_lines = get_ascii_art(info["type"])

    right_lines: list[str] = []

    city_line = f"{location['city']}, {location['country']}"
    right_lines.append(colorize(city_line, "1", no_color))

    if offline_time:
        banner = f"[OFFLINE - dados de {offline_time}]"
        right_lines.append(colorize(banner, "31", no_color))

    for entry in hourly_data:
        right_lines.append(_format_hourly_line(entry, no_color))

    max_lines = max(len(art_lines), len(right_lines))
    art_width = max(len(line) for line in art_lines) if art_lines else 0

    output_lines: list[str] = []
    for i in range(max_lines):
        left = art_lines[i] if i < len(art_lines) else " " * art_width
        left_padded = left.ljust(art_width)
        right = right_lines[i] if i < len(right_lines) else ""
        output_lines.append(f"{left_padded}  {right}")

    return "\n".join(output_lines)

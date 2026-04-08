from datetime import datetime
from wheather.config import parse_args, get_location_path
from wheather.crypto import load_encrypted, save_encrypted
from wheather.api import detect_location, fetch_forecast
from wheather.cache import save_cache, load_cache
from wheather.display import format_output


def _extract_hourly_data(forecast: dict, hours: int) -> list[dict]:
    hourly = forecast["hourly"]
    now = datetime.now()
    current_hour = now.strftime("%Y-%m-%dT%H:00")

    try:
        start_idx = hourly["time"].index(current_hour)
    except ValueError:
        start_idx = 0
        for i, t in enumerate(hourly["time"]):
            if t >= current_hour:
                start_idx = i
                break

    result = []
    for i in range(start_idx, min(start_idx + hours + 1, len(hourly["time"]))):
        hour_str = "Agora" if i == start_idx else f"{hourly['time'][i][11:13]}h"
        result.append({
            "hour": hour_str,
            "temp": hourly["temperature_2m"][i],
            "code": hourly["weather_code"][i],
            "precip": hourly["precipitation_probability"][i],
        })

    return result


def run(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    # 1. Obter localizacao
    location = None
    if not args.refresh_location:
        location = load_encrypted(get_location_path())

    if location is None:
        location = detect_location()
        if location is not None:
            save_encrypted(get_location_path(), location)

    if location is None:
        print("Sem dados disponiveis — execute com conexao primeiro")
        return

    # 2. Buscar previsao
    forecast = fetch_forecast(location["lat"], location["lon"])

    offline_time = None
    if forecast is None:
        cached = load_cache()
        if cached is None:
            print("Sem dados disponiveis — execute com conexao primeiro")
            return
        forecast = cached["forecast"]
        location = cached["location"]
        offline_time = cached["saved_at"]
    else:
        save_cache(forecast, location)

    # 3. Formatar e exibir
    hourly_data = _extract_hourly_data(forecast, args.hours)
    output = format_output(location, hourly_data, no_color=args.no_color, offline_time=offline_time)
    print(output)


if __name__ == "__main__":
    run()

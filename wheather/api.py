import requests
from wheather.config import OPEN_METEO_URL, IP_API_URL, REQUEST_TIMEOUT


def detect_location() -> dict | None:
    try:
        resp = requests.get(IP_API_URL, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
        return {
            "city": data.get("city", data.get("city", "?")),
            "country": data.get("country_code", data.get("countryCode", "?")),
            "lat": data.get("latitude", data.get("lat")),
            "lon": data.get("longitude", data.get("lon")),
        }
    except Exception:
        return None


def fetch_forecast(lat: float, lon: float) -> dict | None:
    params = {
        "latitude": round(lat, 1),
        "longitude": round(lon, 1),
        "hourly": "temperature_2m,weather_code,precipitation_probability",
        "timezone": "auto",
        "forecast_days": 2,
    }
    try:
        resp = requests.get(OPEN_METEO_URL, params=params, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.json()
    except Exception:
        return None

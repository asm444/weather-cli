from datetime import datetime
from wheather.config import get_cache_path
from wheather.crypto import save_encrypted, load_encrypted


def save_cache(forecast: dict, location: dict) -> None:
    data = {
        "forecast": forecast,
        "location": location,
        "saved_at": datetime.now().strftime("%d/%m %H:%M"),
    }
    save_encrypted(get_cache_path(), data)


def load_cache() -> dict | None:
    return load_encrypted(get_cache_path())

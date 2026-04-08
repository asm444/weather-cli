import argparse
import os

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"
IP_API_URL = "https://ipapi.co/json/"
REQUEST_TIMEOUT = 3
DEFAULT_HOURS = 6

PBKDF2_SALT = b"wheather-location-salt-v1"
PBKDF2_ITERATIONS = 480_000


def get_config_dir() -> str:
    return os.path.join(os.path.expanduser("~"), ".config", "wheather")


def get_location_path() -> str:
    return os.path.join(get_config_dir(), "location.enc")


def get_cache_path() -> str:
    return os.path.join(get_config_dir(), "cache.enc")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="wheather",
        description="Previsao do tempo no terminal, estilo neofetch",
    )
    parser.add_argument(
        "--hours", type=int, default=DEFAULT_HOURS,
        help=f"Horas a exibir (padrao: {DEFAULT_HOURS})",
    )
    parser.add_argument(
        "--refresh-location", action="store_true",
        help="Forca re-detectar localizacao por IP",
    )
    parser.add_argument(
        "--no-color", action="store_true",
        help="Desativa cores ANSI",
    )
    return parser.parse_args(argv)

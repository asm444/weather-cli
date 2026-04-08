import os
from wheather.config import get_config_dir, get_location_path, get_cache_path, parse_args


def test_config_dir_uses_xdg_default():
    config_dir = get_config_dir()
    expected = os.path.join(os.path.expanduser("~"), ".config", "wheather")
    assert config_dir == expected


def test_location_path():
    path = get_location_path()
    assert path.endswith("location.enc")


def test_cache_path():
    path = get_cache_path()
    assert path.endswith("cache.enc")


def test_parse_args_defaults():
    args = parse_args([])
    assert args.hours == 6
    assert args.refresh_location is False
    assert args.no_color is False


def test_parse_args_custom_hours():
    args = parse_args(["--hours", "12"])
    assert args.hours == 12


def test_parse_args_flags():
    args = parse_args(["--refresh-location", "--no-color"])
    assert args.refresh_location is True
    assert args.no_color is True

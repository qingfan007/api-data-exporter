from .open_meteo import OpenMeteoProvider
from .coingecko import CoinGeckoProvider

PROVIDERS = {
    "open_meteo": OpenMeteoProvider(),
    "coingecko": CoinGeckoProvider(),
}


def list_providers():
    return list(PROVIDERS.keys())


def get_provider(name: str):
    try:
        return PROVIDERS[name]
    except KeyError:
        raise ValueError(f"Unknown provider: {name}. Available: {list_providers()}")

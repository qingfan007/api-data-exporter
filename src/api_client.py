import requests
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import os
import time

TIMEOUT = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "10"))
DELAY_MS = int(os.getenv("RATE_LIMIT_DELAY_MS", "200"))


class TransientHttpError(Exception): ...


def _rate_limit_delay():
    time.sleep(DELAY_MS / 1000.0)


@retry(stop=stop_after_attempt(3),
       wait=wait_exponential(multiplier=0.5, min=0.5, max=4),
       retry=retry_if_exception_type(TransientHttpError))
def get_json(url: str, headers=None, params=None):
    _rate_limit_delay()
    try:
        resp = requests.get(url, headers=headers, params=params, timeout=TIMEOUT)
    except requests.RequestException as e:
        raise TransientHttpError(str(e)) from e

    if resp.status_code >= 500:
        raise TransientHttpError(f"HTTP {resp.status_code}")

    if resp.status_code != 200:
        raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:200]}")
    return resp.json()

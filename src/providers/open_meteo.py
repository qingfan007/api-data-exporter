from typing import List, Dict, Any
from ..api_client import get_json


class OpenMeteoProvider:
    """
    Daily max/min temperature for Tokyo via Open-Meteo (no key).
    Replace lat/lon/timezone as needed.
    """

    def fetch(self) -> List[Dict[str, Any]]:
        params = {
            "latitude": 35.6762,
            "longitude": 139.6503,
            "daily": "temperature_2m_max,temperature_2m_min",
            "timezone": "Asia/Tokyo",
        }
        data = get_json("https://api.open-meteo.com/v1/forecast", params=params)
        days = data.get("daily", {}).get("time", [])
        tmax = data.get("daily", {}).get("temperature_2m_max", [])
        tmin = data.get("daily", {}).get("temperature_2m_min", [])
        rows: List[Dict[str, Any]] = []
        for i, d in enumerate(days):
            rows.append({
                "date": d,
                "temp_max": tmax[i] if i < len(tmax) else None,
                "temp_min": tmin[i] if i < len(tmin) else None,
                "city": "Tokyo",
            })
        return rows

import requests


def get_current_weather(latitude, longitude):
    """Fetch current conditions from Open-Meteo; no API key is required."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation",
        "daily": "precipitation_sum",
        "forecast_days": 1,
        "timezone": "auto",
    }
    response = requests.get(url, params=params, timeout=8)
    response.raise_for_status()
    payload = response.json()
    current = payload["current"]
    daily = payload.get("daily", {})
    rainfall = daily.get("precipitation_sum", [current.get("precipitation", 0)])[0]
    return {
        "temperature": float(current["temperature_2m"]),
        "humidity": float(current["relative_humidity_2m"]),
        "rainfall": float(rainfall or 0),
        "label": "Open-Meteo current conditions and today's precipitation forecast",
    }

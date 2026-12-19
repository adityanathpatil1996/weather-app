import requests


WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "weather_code",
            "wind_speed_10m"
        ],
        "daily": [
            "weather_code",
            "temperature_2m_max",
            "temperature_2m_min"
        ],
        "forecast_days": 5,
        "timezone": "auto"
    }

    response = requests.get(WEATHER_URL, params=params, timeout=60)
    response.raise_for_status()

    data = response.json()

    return data

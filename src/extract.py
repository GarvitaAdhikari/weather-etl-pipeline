import requests

API_URL = "https://api.open-meteo.com/v1/forecast"


def extract_weather(latitude=19.0760, longitude=72.8777):
    """Fetch hourly weather data for a location (default: Mumbai)."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "Asia/Kolkata",
        "forecast_days": 3,
    }
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    data = extract_weather()
    print(list(data.keys()))
    print(data["hourly"]["time"][:3])
    print(data["hourly"]["temperature_2m"][:3])
"""Weather API Demo (sample project).
Uses Python requests to call a weather API.
Replace the placeholder API key with your own key.
If no key is set, sample fallback data is shown.
Run: pip install requests, then python weather_api_demo.py
"""
import os

try:
    import requests
except ImportError:
    requests = None

API_KEY = os.environ.get("WEATHER_API_KEY", "YOUR_API_KEY_HERE")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

SAMPLE = {"city": "Patna", "temperature_c": 28, "description": "sample clear sky", "humidity": 60}


def get_weather(city="Patna"):
    if requests is None or API_KEY == "YOUR_API_KEY_HERE":
        print("Using sample fallback data (no API key set).")
        return SAMPLE
    try:
        response = requests.get(BASE_URL, params={"q": city, "appid": API_KEY, "units": "metric"}, timeout=10)
        response.raise_for_status()
        data = response.json()
        return {"city": data["name"], "temperature_c": data["main"]["temp"], "description": data["weather"][0]["description"], "humidity": data["main"]["humidity"]}
    except Exception as error:
        print("API call failed, using sample fallback:", error)
        return SAMPLE


if __name__ == "__main__":
    print(get_weather("Patna"))

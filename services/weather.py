import os

import requests
from pydantic import BaseModel

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


class WeatherRequest(BaseModel):
    city: str


def fetch_weather(city: str) -> dict:
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return {
            "success": False,
            "message": f"Unable to fetch weather for {city}",
        }

    data = response.json()

    return {
        "success": True,
        "city": city,
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
    }

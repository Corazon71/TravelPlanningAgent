import os

import requests
from pydantic import BaseModel

OPENTRIPMAP_API_KEY = os.getenv("OPENTRIPMAP_API_KEY")


class AttractionRequest(BaseModel):
    city: str


def fetch_attractions(city: str) -> dict:
    geoname_url = "https://api.opentripmap.com/0.1/en/places/geoname"

    geoname_response = requests.get(
        geoname_url,
        params={
            "name": city,
            "apikey": OPENTRIPMAP_API_KEY,
        },
    )

    if geoname_response.status_code != 200:
        return {
            "success": False,
            "message": f"Unable to find coordinates for {city}",
        }

    geoname_data = geoname_response.json()

    if geoname_data.get("status") != "OK":
        return {
            "success": False,
            "message": f"City '{city}' not found",
        }

    lat = geoname_data["lat"]
    lon = geoname_data["lon"]

    attractions_url = "https://api.opentripmap.com/0.1/en/places/radius"

    attractions_response = requests.get(
        attractions_url,
        params={
            "radius": 5000,
            "lon": lon,
            "lat": lat,
            "rate": 2,
            "limit": 20,
            "apikey": OPENTRIPMAP_API_KEY,
        },
    )

    if attractions_response.status_code != 200:
        return {
            "success": False,
            "message": f"Unable to fetch attractions for {city}",
        }

    attractions_data = attractions_response.json()
    features = attractions_data.get("features", [])

    places = [
        feature["properties"]
        for feature in features
        if feature.get("properties", {}).get("name")
    ]

    places.sort(key=lambda x: x.get("rate", 0), reverse=True)

    attractions = []

    for place in places:
        name = place.get("name")

        if name and name not in attractions:
            attractions.append(name)

        if len(attractions) >= 5:
            break

    return {
        "success": True,
        "city": city,
        "attractions": attractions,
    }

import os

from pydantic import BaseModel
from serpapi import Client

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")


class FlightRequest(BaseModel):
    departure_id: str
    arrival_id: str
    departure_date: str
    return_date: str | None = None


def search_flights(
    departure_id: str,
    arrival_id: str,
    departure_date: str,
    return_date: str | None = None,
) -> dict:
    try:
        client = Client(api_key=SERPAPI_API_KEY)

        params = {
            "engine": "google_flights",
            "departure_id": departure_id,
            "arrival_id": arrival_id,
            "outbound_date": departure_date,
            "currency": "USD",
            "hl": "en",
        }

        if return_date:
            params["return_date"] = return_date

        results = client.search(params)

        if "error" in results:
            return {
                "success": False,
                "message": results["error"],
            }

        best_flights = results.get("best_flights", [])
        flights = []

        for flight in best_flights[:3]:
            first_leg = flight["flights"][0]

            flights.append({
                "airline": first_leg.get("airline"),
                "flight_number": first_leg.get("flight_number"),
                "departure_airport": first_leg.get(
                    "departure_airport",
                    {},
                ).get("id"),
                "arrival_airport": first_leg.get(
                    "arrival_airport",
                    {},
                ).get("id"),
                "duration_minutes": flight.get("total_duration"),
                "price": flight.get("price"),
                "type": flight.get("type"),
            })

        return {
            "success": True,
            "departure_id": departure_id,
            "arrival_id": arrival_id,
            "departure_date": departure_date,
            "return_date": return_date,
            "flights": flights,
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e),
        }

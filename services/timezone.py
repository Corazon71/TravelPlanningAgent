import requests
from pydantic import BaseModel


class TimezoneRequest(BaseModel):
    timezone: str


def fetch_timezone(timezone: str) -> dict:
    url = "https://timeapi.io/api/v1/timezone/zone"

    response = requests.get(
        url,
        params={"timeZone": timezone},
    )

    if response.status_code != 200:
        return {
            "success": False,
            "message": f"Unable to fetch time information for {timezone}",
        }

    data = response.json()

    return {
        "success": True,
        "timezone": data["timezone"],
        "local_time": data["local_time"],
        "day_of_week": data["day_of_week"],
    }

import os

import requests
from pydantic import BaseModel

EXCHANGE_RATE_API_KEY = os.getenv("EXCHANGE_RATE_API_KEY")


class CurrencyRequest(BaseModel):
    from_currency: str
    to_currency: str
    amount: float


def convert_currency(from_currency: str, to_currency: str, amount: float) -> dict:
    url = (
        f"https://v6.exchangerate-api.com/v6/{EXCHANGE_RATE_API_KEY}/pair/"
        f"{from_currency}/{to_currency}/{amount}"
    )

    response = requests.get(url)

    if response.status_code != 200:
        return {
            "success": False,
            "message": "Unable to convert currency",
        }

    data = response.json()

    return {
        "success": True,
        "from_currency": from_currency,
        "to_currency": to_currency,
        "amount": amount,
        "exchange_rate": data["conversion_rate"],
        "converted_amount": data["conversion_result"],
    }

from dotenv import load_dotenv
from fastapi import FastAPI
from services.attractions import AttractionRequest, fetch_attractions
from services.currency import CurrencyRequest, convert_currency
from services.flights import FlightRequest, search_flights
from services.timezone import TimezoneRequest, fetch_timezone
from services.weather import WeatherRequest, fetch_weather

load_dotenv()

app = FastAPI(title="Travel Assistant Backend")

@app.get("/")
def root():
    return {"status": "running"}


@app.post("/weather")
def get_weather(request: WeatherRequest):
    return fetch_weather(request.city)


@app.post("/timezone")
def get_timezone(request: TimezoneRequest):
    return fetch_timezone(request.timezone)


@app.post("/currency")
def convert_currency_endpoint(request: CurrencyRequest):
    return convert_currency(
        request.from_currency,
        request.to_currency,
        request.amount,
    )


@app.post("/attractions")
def get_attractions(request: AttractionRequest):
    return fetch_attractions(request.city)


@app.post("/flights")
def get_flights(request: FlightRequest):
    return search_flights(
        request.departure_id,
        request.arrival_id,
        request.departure_date,
        request.return_date,
    )

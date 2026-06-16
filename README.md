# AI Travel Planning Assistant Backend

A FastAPI backend powering a Retell AI Travel Planning Assistant. The backend exposes multiple REST endpoints that integrate with external APIs to provide real-time travel information including weather, local time, currency conversion, attractions, and flight search.

---

## Features

* 🌤️ Real-time Weather Information
* 🌍 Timezone & Local Time Lookup
* 💱 Currency Conversion
* 🏛️ Tourist Attractions Discovery
* ✈️ Flight Search
* 🤖 Retell AI Function Calling Integration

---

## Architecture

```text
User
  │
  ▼
Retell AI Agent
  │
  ▼
Custom Functions
  │
  ▼
FastAPI Backend
  │
  ├── OpenWeather API
  ├── TimeAPI
  ├── Exchange Rate API
  ├── OpenTripMap API
  └── SerpAPI (Google Flights)
```

---

## API Endpoints

### Weather

```http
POST /weather
```

Request:

```json
{
  "city": "Tokyo"
}
```

---

### Timezone

```http
POST /timezone
```

Request:

```json
{
  "timezone": "Asia/Tokyo"
}
```

---

### Currency Conversion

```http
POST /currency
```

Request:

```json
{
  "from_currency": "INR",
  "to_currency": "JPY",
  "amount": 100000
}
```

---

### Attractions

```http
POST /attractions
```

Request:

```json
{
  "city": "Tokyo"
}
```

---

### Flights

```http
POST /flights
```

Request:

```json
{
  "departure_id": "BKK",
  "arrival_id": "NRT",
  "departure_date": "2026-06-20",
  "return_date": "2026-06-27"
}
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
OPENWEATHER_API_KEY=your_key
EXCHANGE_RATE_API_KEY=your_key
OPENTRIPMAP_API_KEY=your_key
SERPAPI_API_KEY=your_key
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Swagger UI:

```text
http://localhost:8000/docs
```

---

## Retell AI Integration

This backend is designed to be used with Retell AI custom functions.

Configured Functions:

* get_weather
* get_timezone
* convert_currency
* get_attractions
* get_flights

Retell sends function parameters to FastAPI endpoints, and the backend returns structured JSON responses that are converted into natural conversational replies by the LLM.

---

## Error Handling

The backend includes handling for:

* Invalid inputs
* Missing parameters
* Third-party API failures
* Empty flight search results
* Network errors

All errors are returned in a structured format suitable for Retell AI tool responses.

---

## Future Improvements

* Airport code resolution service
* Hotel search integration
* Travel itinerary generation
* Attraction ranking improvements
* Flight recommendation scoring
* Multi-city trip planning

---

## Tech Stack

* Python
* FastAPI
* Retell AI
* OpenWeather API
* TimeAPI
* Exchange Rate API
* OpenTripMap API
* SerpAPI
* ngrok

---

The project was developed as part of a Travel Planning Assistant assignment using Retell AI and FastAPI.

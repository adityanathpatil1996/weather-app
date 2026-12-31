# Weather App

A Python-based weather application that retrieves real-time weather information and a five-day weather forecast for any supported city using the Open-Meteo API.

## Features

- Search for weather information by city name.
- Retrieve geographical coordinates using the Open-Meteo Geocoding API.
- Display current weather conditions.
- Display current temperature and apparent temperature.
- Display relative humidity and wind speed.
- Display a five-day weather forecast.
- Convert WMO weather codes into readable weather descriptions.
- Handle API and network errors.
- Validate empty city name input.

## Technologies Used

- **Python** – Application development.
- **Requests** – HTTP requests and API integration.
- **Open-Meteo API** – Weather and geographical data.

## Project Structure

```text
weather-app/
│
├── main.py
├── requirements.txt
├── .gitignore
│
├── services/
│   ├── __init__.py
│   ├── geocoding.py
│   └── weather.py
│
└── utils/
    ├── __init__.py
    └── weather_codes.py
```

## APIs Used

### 1. Open-Meteo Geocoding API

Used to retrieve geographical coordinates based on the city name.

[https://geocoding-api.open-meteo.com/v1/search](https://geocoding-api.open-meteo.com/v1/search)

### 2. Open-Meteo Weather API

Used to retrieve current weather conditions and the five-day forecast using latitude and longitude.

[https://api.open-meteo.com/v1/forecast](https://api.open-meteo.com/v1/forecast)

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- pip package manager.

### 1. Clone the repository

```bash
git clone https://github.com/adityanathpatil1996/weather-app.git
cd weather-app
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

Enter a city name when prompted to retrieve its current weather and five-day forecast.

## Example Output

```text
Enter city name: London

Temperature: 8.1 °C
Humidity: 89 %
Feels Like: 5.7 °C
Condition: Overcast
Wind Speed: 10.4 km/h

5-Day Forecast

Date: 2026-12-19
Condition: Moderate rain
Maximum Temperature: 9.5 °C
Minimum Temperature: 7.9 °C
```

*Weather values are illustrative and will vary depending on the city and time of the request.*

## Error Handling

The application includes handling for:

- Cities that cannot be found.
- Network connection failures.
- HTTP/API request errors.
- Empty city name input.

## Dependencies

The project uses the Python Requests library for making HTTP requests. Dependencies are listed in `requirements.txt`.

## Data Source

Weather and geographical information are provided by [Open-Meteo](https://open-meteo.com/).

## License

This project is intended for educational and portfolio purposes.

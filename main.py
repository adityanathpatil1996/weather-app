import requests
from services.geocoding import get_coordinates
from services.weather import get_weather
from utils.weather_codes import get_weather_description


def main():

    city = input("Enter city name: ")

    if not city.strip():
        print("Please enter a city name.")
        return

    try:
        location = get_coordinates(city)

        if location is None:
            print("City not found.")
            return

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather = get_weather(latitude, longitude)

    except requests.exceptions.RequestException as error:
        print(f"Network or API Error: {error}")
        return

    current = weather["current"]
    current_units = weather["current_units"]

    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    feels_like = current["apparent_temperature"]
    weather_code = current["weather_code"]
    wind_speed = current["wind_speed_10m"]

    print("Temperature:", temperature, current_units["temperature_2m"])
    print("Humidity:", humidity, current_units["relative_humidity_2m"])
    print("Feels Like:", feels_like, current_units["apparent_temperature"])
    print("Condition:", get_weather_description(weather_code))
    print("Wind Speed:", wind_speed, current_units["wind_speed_10m"])

    daily = weather["daily"]

    print("\n5-Day Forecast")

    for i in range(5):
        date = daily["time"][i]
        daily_weather_code = daily["weather_code"][i]
        max_temp = daily["temperature_2m_max"][i]
        min_temp = daily["temperature_2m_min"][i]

        description = get_weather_description(daily_weather_code)

        print(f"\nDate: {date}")
        print(f"Condition: {description}")
        print(f"Maximum Temperature: {max_temp} °C")
        print(f"Minimum Temperature: {min_temp} °C")


if __name__ == "__main__":
    main()

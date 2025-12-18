import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_weather(city, api_key):
    # Build the API URL with city and api_key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    return response

def display_weather(weather_data):
    city_name = weather_data["name"]
    temperature = weather_data["main"]["temp"]
    description = weather_data["weather"][0]["description"]
    humidity = weather_data["main"]["humidity"]

    print(f"\n*** Weather in {city_name} ***")
    print(f"Temperature: {temperature}°C")
    print(f"Description: {description}")
    print(f"Humidity: {humidity}%")

def main():
    API_KEY = os.getenv("WEATHER_API_KEY")
    if not API_KEY:
        print("Error: WEATHER_API_KEY not found in environment variables")
        return

    while True:
        city = input("Choose a city: ")

        if city.lower() == 'quit':
            print('Goodbye!')
            break
        
        response = get_weather(city, API_KEY)

        if response.status_code == 200:
            data = response.json()
            display_weather(data)
        elif response.status_code == 404:
            print("City not found! Please check the spelling.")
        else:
            print(f"Error: Unable to fetch weather data (Status code: {response.status_code})")
        
main()
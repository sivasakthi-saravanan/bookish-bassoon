
import requests

API_KEY = "99ca9c5ce0ae0b10e5ea21653ca54d21" 
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

city = input("Enter city name: ")
url = BASE_URL + "q=" + city + "&appid=" + API_KEY + "&units=metric"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    main = data['main']
    weather = data['weather'][0]
    print(f"City: {city}")
    print(f"Temperature: {main['temp']}°C")
    print(f"Humidity: {main['humidity']}%")
    print(f"Condition: {weather['description']}")
else:
    print("City not found, please try again!")
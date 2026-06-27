import urllib.request
import json



def main():
    city = input("Enter the city name: ")
    get_weather_data(city)

def get_weather_data(city):
    url = f'https://api.weatherapi.com/v1/current.json?key=YOUR_API_KEY&q={city}&aqi=no'
    try:
        with urllib.request.urlopen(url) as response:
            if response.status == 200:
                data = json.load(response)
                print(data)
    except urllib.error.URLError as e:
        print(f"Failed to reach the server. Reason: {e.reason}")


main()
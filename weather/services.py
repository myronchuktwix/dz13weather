import requests
from decouple import config

def get_weather(city):
    api_key = config('OPENWEATHER_API_KEY')
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric',
        'lang': 'uk'
    }
    
    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        return response.json()
    return None
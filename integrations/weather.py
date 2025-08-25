
import os
import requests
from typing import List, Dict

OPENWEATHER_API = os.getenv('OPENWEATHER_API_KEY')


def get_weather_forecast(city: str) -> List[Dict]:
    """Return 5-day forecast if key available; else empty list."""
    if not OPENWEATHER_API:
        return []
    try:
        # Use OpenWeather Geocoding to get lat/lon
        geo = requests.get(
            'https://api.openweathermap.org/geo/1.0/direct',
            params={'q': city, 'limit': 1, 'appid': OPENWEATHER_API}, timeout=15
        ).json()
        if not geo:
            return []
        lat, lon = geo[0]['lat'], geo[0]['lon']
        data = requests.get(
            'https://api.openweathermap.org/data/2.5/forecast',
            params={'lat': lat, 'lon': lon, 'appid': OPENWEATHER_API, 'units': 'metric', 'lang': 'he'}, timeout=15
        ).json()
        # Reduce to daily noon entries
        days = {}
        for item in data.get('list', []):
            dt_txt = item['dt_txt']
            if '12:00:00' in dt_txt:
                day = dt_txt.split(' ')[0]
                days[day] = {
                    'date': day,
                    'temp_c': item['main']['temp'],
                    'desc': item['weather'][0]['description'],
                }
        return list(days.values())
    except Exception:
        return []

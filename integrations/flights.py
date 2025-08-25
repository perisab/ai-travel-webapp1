
import os
import requests
from typing import List, Dict
from datetime import datetime, timedelta

AMADEUS_API_KEY = os.getenv('AMADEUS_API_KEY')
AMADEUS_API_SECRET = os.getenv('AMADEUS_API_SECRET')


def _amadeus_token() -> str:
    url = 'https://test.api.amadeus.com/v1/security/oauth2/token'
    r = requests.post(url, data={
        'grant_type': 'client_credentials',
        'client_id': AMADEUS_API_KEY,
        'client_secret': AMADEUS_API_SECRET
    }, timeout=15)
    return r.json().get('access_token')


def search_flights(origin: str, destination: str, days: int) -> List[Dict]:
    if not (AMADEUS_API_KEY and AMADEUS_API_SECRET):
        return []
    try:
        token = _amadeus_token()
        if not token:
            return []
        today = datetime.utcnow().date() + timedelta(days=14)
        date_out = today.isoformat()
        url = 'https://test.api.amadeus.com/v2/shopping/flight-offers'
        params = {
            'originLocationCode': origin[:3].upper() if len(origin) >= 3 else 'TLV',
            'destinationLocationCode': destination[:3].upper() if len(destination) >= 3 else 'FCO',
            'departureDate': date_out,
            'adults': 1,
            'currencyCode': 'USD',
            'max': 5
        }
        r = requests.get(url, headers={'Authorization': f'Bearer {token}'}, params=params, timeout=20)
        data = r.json()
        out = []
        for offer in data.get('data', [])[:5]:
            price = offer['price']['total']
            seg0 = offer['itineraries'][0]['segments'][0]
            out.append({
                'airline': seg0['carrierCode'],
                'from': seg0['departure']['iataCode'],
                'to': seg0['arrival']['iataCode'],
                'depart': seg0['departure']['at'],
                'arrive': seg0['arrival']['at'],
                'price': price,
            })
        return out
    except Exception:
        return []

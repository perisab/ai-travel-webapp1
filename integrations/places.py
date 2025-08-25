
import os
import requests
from typing import List, Dict

GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')


def search_places(city: str, interests: List[str]) -> List[Dict]:
    """Search places via Google Places Text Search if api key available; else empty list."""
    if not GOOGLE_API_KEY:
        return []
    queries = [f"{interest} in {city}" for interest in interests]
    results = []
    try:
        for q in queries:
            r = requests.get(
                'https://maps.googleapis.com/maps/api/place/textsearch/json',
                params={'query': q, 'key': GOOGLE_API_KEY, 'language': 'he'}, timeout=15
            ).json()
            for p in r.get('results', [])[:3]:
                results.append({
                    'name': p.get('name'),
                    'rating': p.get('rating'),
                    'address': p.get('formatted_address'),
                    'type': q.split(' in ')[0],
                })
        return results[:15]
    except Exception:
        return []

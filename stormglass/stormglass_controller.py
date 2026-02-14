import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_stormglass_data(lat, lng):
    api_key = os.getenv('STORMGLASS_API_KEY')
    if not api_key:
        raise ValueError("La clé API Stormglass n'est pas définie dans les variables d'environnement.")

    response = requests.get(
        'https://api.stormglass.io/v2/weather/point',
        params={
            'lat': lat,
            'lng': lng,
            'params': 'swellHeight,waveHeight',
        },
        headers={
            'Authorization': api_key
        }
    )
    response.raise_for_status()
    return response.json()

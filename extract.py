import requests
import pandas as pd
import time

def extract_pokemon(limit):
    """
    Extrai dados da PokéAPI com controle de requisições.
    """
    url = f"https://pokeapi.co/api/v2/pokemon?limit={limit}"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"❌ Erro ao acessar a API. Status: {response.status_code}")
        return pd.DataFrame()

    data = response.json()

    if 'results' not in data:
        print("❌ Resposta inesperada da API:", data)
        return pd.DataFrame()

    pokemon_data = []
    for item in data['results']:
        detail = requests.get(item['url']).json()
        time.sleep(0.2)  # evita bloqueio por rate limit
        pokemon_data.append({
            'id': detail.get('id'),
            'name': detail.get('name'),
            'height': detail.get('height'),
            'weight': detail.get('weight'),
            'base_experience': detail.get('base_experience'),
            'types': ', '.join([t['type']['name'] for t in detail.get('types', [])])
        })

    df = pd.DataFrame(pokemon_data)
    return df

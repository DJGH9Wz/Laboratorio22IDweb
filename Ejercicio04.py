import requests

url = "https://pokeapi.co/api/v2/pokemon/"

params = {
    "limit": 10,
    "offset": 0
}

r = requests.get(url, params=params)
data = r.json()

print("10 Primeros pokemones: ")
for pokemon in data["results"]:
    print("- ",pokemon["name"])



import requests
base_url = "https://pokeapi.co/api/v2/"
def get_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    print(response)
pokemon_name = "pikachu"
get_info(pokemon_name)
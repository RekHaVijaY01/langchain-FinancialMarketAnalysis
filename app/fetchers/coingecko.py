import requests

def fetch_crypto(id="bitcoin"):
    url = f"https://api.coingecko.com/api/v3/coins/{id}"
    return requests.get(url).json()

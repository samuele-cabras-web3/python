import requests
from config import HEADERS, URL, get_api_key

def fetch_transactions(wallet_address: str):
    """Fetch recent transactions for a given Etherscan wallet address."""
    params = {
        "chainid": 1,
        "module": "account",
        "action": "txlist",
        "address": wallet_address,
        "page": 1,
        "offset": 5,
        "sort": "desc",
        "apikey": get_api_key()
    }

    try:
        response = requests.get(URL, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        response_data = response.json()
        return response_data

    except (requests.exceptions.RequestException, KeyError, ValueError) as e:
        print(f"Error fetching transactions: {e}")
        return

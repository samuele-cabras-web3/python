import requests
from config import HEADERS, URL, get_api_key

def fetch_transactions(wallet_address: str):
    """Fetch recent transactions for a given Etherscan wallet address."""
    # Query parameters defining which Etherscan transactions to fetch (newest first)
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

    # Catch network and data/parsing errors without catching user Ctrl+C interrupts
    except (requests.exceptions.RequestException, KeyError, ValueError) as e:
        print(f"Error fetching transactions: {e}")
        return

import requests

from config import (
    API_URL,
    CHAIN_ID,
    DEFAULT_PAGE,
    DEFAULT_PER_PAGE,
    DEFAULT_SORT,
    HEADERS,
    READ_TIMEOUT,
    get_api_key,
)


def fetch_transactions(wallet_address: str) -> dict | None:
    """Fetch recent transactions for a given Etherscan wallet address."""
    params = {
        "chainid": CHAIN_ID,
        "module": "account",
        "action": "txlist",
        "address": wallet_address,
        "page": DEFAULT_PAGE,
        "offset": DEFAULT_PER_PAGE,
        "sort": DEFAULT_SORT,
        "apikey": get_api_key(),
    }

    try:
        response = requests.get(
            API_URL,
            headers=HEADERS,
            params=params,
            timeout=READ_TIMEOUT,
)
        response.raise_for_status()
        response_data = response.json()
        return response_data
    except (requests.exceptions.RequestException, ValueError) as e:
        print(f"Error fetching transactions: {e}")
        return None
 
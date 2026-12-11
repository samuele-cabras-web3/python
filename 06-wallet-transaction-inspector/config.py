import os
from dotenv import load_dotenv

load_dotenv()

def get_api_key() -> str:
    api_key = os.getenv("ETHERSCAN_API_KEY", "").strip()
    if not api_key:
        raise ValueError
    return api_key

URL = "https://api.etherscan.io/v2/api"
HEADERS = {"User-Agent": "WalletTransactionInspector/1.0"}
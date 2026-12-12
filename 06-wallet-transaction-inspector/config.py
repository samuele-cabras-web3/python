import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Etherscan API V2 configuration
API_URL: str = "https://api.etherscan.io/v2/api"
CHAIN_ID: int = 1

# HTTP requests headers
HEADERS: dict[str, str] = {"User-Agent": "WalletTransactionInspector/1.0"}

# Default transaction settings
DEFAULT_PAGE: int = 1
DEFAULT_PER_PAGE: int = 100
DEFAULT_SORT: str = "desc"
READ_TIMEOUT: float = 10.0

def get_api_key() -> str:
    """Retrieve Etherscan API key securely from environment variables.
    Raises:
        ValueError: If the API key is missing or empty.
    """

    api_key = os.getenv("ETHERSCAN_API_KEY", "").strip()
    if not api_key:
        raise ValueError
    return api_key
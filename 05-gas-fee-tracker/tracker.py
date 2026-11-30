import os
import time
import requests
from dotenv import load_dotenv

MAX_GAS_THRESHOLD = 1.0

# Load enviroment variables from .env file
load_dotenv()

def get_api_key() -> str:
    """Retrieve Etherscan API key securely from environment variables."""
    api_key: str = os.getenv ("GasTracker", "").strip()
    if not api_key:
        raise ValueError("Missing GasTracker .env file")
    return api_key

def format_propose_gas_price(propose_gas_price: str) -> float:
    """Convert proposed gas price string to float for threshold comparison."""
    return float(propose_gas_price)

# Configure Etherscan Gas Oracle API endpoint, query parametres, and headers
URL = "https://api.etherscan.io/v2/api"
params = {
    "chainid": "1",
    "module": "gastracker",
    "action": "gasoracle",
    "apikey": get_api_key()
}

headers = {"User-Agent": "GasTracker/1.0"}

def main():
    """tart the continuos Ethereum gas fee polling loop."""

    try:
        # Start continuous polling loop to  monitor Ethereum gas prices
        while True:
            print("Fetching latest blockchain data...")

            try:
                # Fetch gas price data with timeout and HTTP status validation
                response = requests.get(URL, params=params, headers=headers, timeout=10)
                response.raise_for_status()
                data = response.json()

                # Validate Etherscan API response status bfore reading gas prices
                if data.get("status") != "1" or not isinstance(data.get("result"), dict):
                    raise ValueError(f"Etherscan API error: {data.get('result', 'Unknown error')}")
                # Parse JSON response and display Safe, Proposed, and Fast gas prices
                result = data["result"]
                safe_gas_price = result["SafeGasPrice"]
                propose_gas_price= result["ProposeGasPrice"]
                fast_gas_price = result["FastGasPrice"]
                print(f"Safe Gas Price: {safe_gas_price} Gwei")
                print(f"Propose Gas Price: {propose_gas_price} Gwei")
                print(f"Fast Gas Price: {fast_gas_price} Gwei")

                # Alert user when proposed gas price drops below the target threshold
                gas_price_num = format_propose_gas_price(propose_gas_price)

                if gas_price_num < MAX_GAS_THRESHOLD:
                    print("Low gas fee detected! Ready to transact.")

            # Handle network, HTTP or API errors without crashing the polling loop
            except (requests.exceptions.RequestException, KeyError, ValueError) as e:
                print(f"Error fetching or parsing gas data: {e}")

            print("-" * 40)
            # Wait 15 seconds before the next API request to respect rate limits
            time.sleep(15)

    # Gracefully exit the loop when interrupted by the user (Ctrl+C)
    except KeyboardInterrupt:
        print("\nPolling stopped safely by user.")

# Run the tracker only when executed directly as the main script
if __name__ == "__main__":
    main()
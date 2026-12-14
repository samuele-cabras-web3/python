from decimal import Decimal
from typing import Any
import requests

RPC_URL: str = "https://ethereum-rpc.publicnode.com"
ADDRESS = "0x742d35Cc6634C0532925a3b844Bc454e4438f44e"

def call_rpc(
    url: str,
    method: str,
    params: list,
    request_id: int = 1
) -> Any:
    """Send a JSON-RPC request and return the result field."""
    # Build the payload according to the Ethereum JSON-RPC 2.0 specification
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": request_id
    }

    try:
        # Enforce a 10-second timeout to prevent hanging requests
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        data: Any = response.json()

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Network/HTTP error: {exc}") from exc

    except ValueError as exc:
        raise RuntimeError("Invalid JSON response") from exc

    # Check for application-level RPC errors (HTTP status can still be 200 OK)
    if "error" in data:
        raise RuntimeError(f"RPC error {data['error'].get('code')}: {data['error'].get('message')}")
    result = data.get("result")

    if result is None:
        raise RuntimeError("Missing result in RPC response")
    return result

def main() -> None:
    """Fetch the latest block number and ETH balance and print them."""  
    block_method = "eth_blockNumber"
    block_params = []
    block_hex = call_rpc(RPC_URL, block_method, block_params, request_id=1)

    # Convert the hexadecimal block number returned by the node to an integer
    block_number = int(block_hex, 16)

    balance_method = "eth_getBalance"
    balance_params = [ADDRESS, "latest"]
    balance_hex = call_rpc(RPC_URL, balance_method, balance_params, request_id=2)

    # Convert the balance from wei (hexadecimal) to ETH using Decimal for exact precision
    balance_ether = Decimal(int(balance_hex, 16)) / Decimal(10**18)

    print("-" * 40)
    print(f"Current block number: {block_number}")
    print(f"Address: {ADDRESS}")
    print(f"Balance: {balance_ether:.6f} ETH")

if __name__ == "__main__":
    main()
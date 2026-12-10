import os
from datetime import datetime, timezone
import requests
from dotenv import load_dotenv

load_dotenv()

def get_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("GasTracker", "").strip()
    if not api_key:
        raise ValueError
    return api_key

URL = "https://api.etherscan.io/v2/api"
HEADERS = {"User-Agent": "GasTracker/1.0"}

def main():
    wallet_address = input("Enter a Ethereumwallet address:").strip()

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
        response = requests.get(URL, headers=HEADERS, params=params)
        response.raise_for_status()
        response_data = response.json()

    # Handle network, HTTP or API errors without crashing the polling loop
    except (requests.exceptions.RequestException, KeyError, ValueError) as e:
        print(f"Error fetching or parsing gas data: {e}")
        return
    # Gracefully exit the loop when interrupted by the user (Ctrl+C)
    except KeyboardInterrupt:
        print("stopped safely by user.")
        return

    if response.status_code == 200 and response_data.get("status") ==  "1":
        raw_result = response_data.get("result")
        transactions = raw_result[:5] if isinstance(raw_result, list) else []
    else:
        print("No transactions found or an error occurred.")
        return

    for tx in transactions:
        sender = tx.get("from", "N/A")
        receiver = tx.get("to", "N/A")
        wei_str = tx.get("value", "0")
        timestamp_str = tx.get("timeStamp", "0")
        is_error = tx.get("isError", "0") 

        eth_amount = int(wei_str) / 10**18
        dt_object = datetime.fromtimestamp(int(timestamp_str), tz=timezone.utc)
        readable_date = dt_object.strftime("%Y-%m-%d %H:%M:%S")
        status = "Failed" if is_error == "1" else "Success"
        short_sender = f"{sender[:6]}...{sender[-4:]}" if len(sender) > 10 else sender
        short_receiver = f"{receiver[:6]}...{receiver[-4:]}" if len(receiver) > 10 else receiver
        direction = "OUT" if sender.lower() == wallet_address.lower() else "IN"

        print("-" * 40)
        print(f"UTC Date: {readable_date} [{direction}]")
        print(f"From: {short_sender}")
        print(f"To: {short_receiver}")
        print(f"Amount: {eth_amount:.6f} ETH")
        print(f"Status: {status}")

if __name__ == "__main__":
    main()






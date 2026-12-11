from etherscan_client import fetch_transactions
from transactions import print_transactions


def main():
    """Prompt for a wallet address, fetch recent transactions, and print recent results."""
    try:
        wallet_address = input("Enter a Ethereumwallet address:").strip()
        response_data = fetch_transactions(wallet_address)

        # Etherscan uses status == "1" for  a valid response; ensure result is a list before slicing
        if response_data is not None and response_data.get("status") == "1":
            raw_result = response_data.get("result")
            transactions = raw_result[:5] if isinstance(
                raw_result, list) else []
            print_transactions(transactions, wallet_address)
        else:
            print("No transactions found or an error occurred.")
            return

    # Handle user Ctrl+C to exit cleanly without printing a traceback
    except KeyboardInterrupt:
        print("stopped safely by user.")
        return


if __name__ == "__main__":
    main()

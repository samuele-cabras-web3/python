from etherscan_client import fetch_transactions
from transactions import print_transactions


def main():
    """Prompt for a wallet address, fetch recent transactions, and print recent results."""
    try:
        wallet_address = input("Enter a Ethereumwallet address:").strip()
        response_data = fetch_transactions(wallet_address)

        if response_data is not None and response_data.get("status") == "1":
            raw_result = response_data.get("result")
            transactions = raw_result[:5] if isinstance(
                raw_result, list) else []
            print_transactions(transactions, wallet_address)
        else:
            print("No transactions found or an error occurred.")
            return

    except KeyboardInterrupt:
        print("stopped safely by user.")
        return


if __name__ == "__main__":
    main()

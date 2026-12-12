from etherscan_client import fetch_transactions
from transactions import print_transactions


def main():
    """Prompt for a wallet address, fetch recent transactions, and print recent results."""
    try:
        wallet_address = input("Enter a Ethereum wallet address:").strip()
        if not wallet_address:
            print("Wallet address cannot be empty.")
            return

        response_data = fetch_transactions(wallet_address)
        if response_data is None:
            return

        # Etherscan uses status == "1" for  a valid response; ensure result is a list before slicing
        if response_data.get("status") == "1":
            raw_result = response_data.get("result")
            transactions = raw_result[:5] if isinstance(
                raw_result, list) else []
            print_transactions(transactions, wallet_address)
        else:
            print("No transactions found or an error occurred.")
            return


    except KeyboardInterrupt:
        print("\nStopped safely by user.")
        return


if __name__ == "__main__":
    main()

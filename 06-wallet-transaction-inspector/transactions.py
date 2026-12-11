from datetime import datetime, timezone


def print_transactions(transactions: list, wallet_address: str):
    """Format transactions fields and print a summary for each transaction."""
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
        short_sender = f"{sender[:6]}...{sender[-4:]}" if len(
            sender) > 10 else sender
        short_receiver = f"{receiver[:6]}...{receiver[-4:]}" if len(
            receiver) > 10 else receiver
        direction = "OUT" if sender.lower() == wallet_address.lower() else "IN"

        print("-" * 40)
        print(f"UTC Date: {readable_date} [{direction}]")
        print(f"Hash: {tx.get('hash', 'N/A')}")
        print(f"From: {short_sender}")
        print(f"To: {short_receiver}")
        print(f"Amount: {eth_amount:.6f} ETH")
        print(f"Status: {status}")

# Ethereum RPC Block and Balance Checker

Developed by [samuele-cabras-web3](https://github.com/samuele-cabras-web3)

A Python script that fetches the latest Ethereum block number and the ETH balance of a configured address using JSON-RPC.

## Features

- Queries the latest block number (`eth_blockNumber`) and wallet balance (`eth_getBalance`) via JSON-RPC.
- Converts hexadecimal values and Wei balances to ETH using `Decimal` for accurate output.
- Handles network/HTTP errors, invalid JSON responses, RPC errors, and missing results cleanly.
- Keeps RPC endpoint and target address configuration clearly defined at the top of `main.py`.

## Project Structure

```text
07-rpc-block-and-balance/
├── main.py # JSON-RPC client logic and main execution flow
├── requirements.txt # Project Python dependencies
└── README.md # Project documentation
```

## Prerequisites

- Python 3.15.2 (tested)
- Dependencies listed in `requirements.txt` (such as `requests`)

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/samuele-cabras-web3/python.git
cd python/o7-rpc-block-and-balance
```

### 2. Install dependencies

Create and activate a virtual environment (optional, recommended), then install the dependencies:

- **Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

- **macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure `RPC_URL` and `ADDRESS`

Update `RPC_URL` and `ADDRESS` near the top of `main.py` if you want to query a different endpoint or wallet address.

### 4. Run the script

```bash
python main.py
```

## Example Output
The following output is an example. Block numbers and wallet balances may change depending on the current Ethereum network state.
Sample terminal output for a configured address:

```text
----------------------------------------
Current block number: 26629480
Address: 0x742d35Cc6634C0532925a3b844Bc454e4438f44e
Balance: 750323.507727 ETH
```

## Notes

- Queries Ethereum Mainnet via a public JSON-RPC endpoint (`ethereum-rpc.publicnode.com`) and reads the latest confirmed state (`latest`).
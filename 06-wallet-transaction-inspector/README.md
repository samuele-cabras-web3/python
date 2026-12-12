# Wallet Transaction Inspector

Developed by [samuele-cabras-web3](https://github.com/samuele-cabras-web3)

A modular Python script that fetches and displays recent Ethereum wallet transactions using the Etherscan API V2.

## Features

- Retrieves recent normal transactions for an Ethereum address via Etherscan API V2.
- Converts transaction values from Wei to ETH using `Decimal` for readable terminal output.
- Handles empty inputs, missing API keys, network/JSON errors, and empty transaction lists cleanly.
- Separates configuration, API requests, transaction formatting, and program flow into focused modules.

## Project Structure

```text
06-wallet-transaction-inspector/
├── main.py                     # User prompt, response handling, and execution flow
├── config.py                   # Environment variable loading and Etherscan API V2 settings
├── etherscan_client.py         # HTTP requests and error handling for Etherscan API V2
├── transactions.py             # Transaction parsing, Wei-to-ETH conversion, and formatting
├── requirements.txt            # Project Python dependencies
├── .env.example                # Template for required environment variables
└── README.md                   # Project documentation
```

## Prerequisites

- Python 3.8 or higher
- A free Etherscan API key (get one at [Etherscan](https://etherscan.io/myapikey))

## How to Run

### 1. Clone the repository

```bash
git clone [https://github.com/samuele-cabras-web3/python.git](https://github.com/samuele-cabras-web3/python.git)
cd python/06-wallet-transaction-inspector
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

### 3. Configure environment variables

Copy `.env.example` to `.env` and replace the placeholder with your `ETHERSCAN_API_KEY`:
Never commit your actual `.env` file to version control (it is excluded via `.gitignore`).

- **Windows (Command Prompt):**

```cmd
copy .env.example .env
```

- **macOS / Linux:**

```bash
cp .env.example .env
```

### 4. Run the script

```bash
python main.py
```

## Example Output

Sample terminal output for an inspected wallet address:

```text
----------------------------------------
UTC Date: 2026-12-12 16:33:59 [IN]
Hash: 0x8fa1104ab6747cdf1153405ee7e564588abbbf27a858ae044741d26477cbe10e3
From: 0x3963...aa49
To: 0xfeee...7ffc
Amount: 0.003873 ETH
Status: Success
```

## Notes

- Queries normal transactions (`txlist`) on Ethereum Mainnet and displays up to the 5 most recent transactions.


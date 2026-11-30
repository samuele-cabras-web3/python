# GAS FEE TRACKER

Developed by samuele-cabras-web3

A terminal-based Ethereum gas fee tracker that monitors real-time network transaction costs using the Etherscan V2 API and alerts when fees drop below a target threshold.

## Features

* **Real-Time Etherscan V2 Integration:** Connects to the Etherscan V2 Gas Oracle endpoint using the `requests` library to fetch live Safe, Proposed, and Fast gas prices (in Gwei) on Ethereum Mainnet.
* **Automated Threshold Alerts:** Parses the proposed gas price into a floating-point value and notifies the user whenever fees drop below the configured threshold (`1.0` Gwei).
* **Secure API Key Management:** Uses `python-dotenv` and `os.getenv` to load the `GasTracker` API key securely from a local `.env` file, raising a `ValueError` if missing.
* **Continuous Polling Loop:** Runs an automated `while True` loop with a 15-second interval (`time.sleep(15)`) to keep gas data continuously updated.
* **Graceful Error & Exit Handling:** Uses `try-except` blocks, request timeouts, HTTP status validation (`raise_for_status`), and `KeyboardInterrupt` handling to prevent crashes and allow safe termination via `Ctrl+C`.

## Technologies Used

* Python 3.15
* `requests` library (for HTTP API calls)
* `python-dotenv` library (for loading environment variables)
* Core concepts used: REST APIs, JSON parsing, environment variables, type hinting, functions, `while` loops, `try-except` error handling, and f-strings.

## How to Run It

1. Get a free API key from [Etherscan](https://etherscan.io).
2. Clone the repository and navigate to the project folder:
```bash
git clone https://github.com/samuele-cabras-web3/python.git
cd 05-gas-fee-tracker
```
3. Install the required libraries:
```bash
pip install -r requirements.txt
```
4. Create a `.env` file in the project folder and add your API key:
```env
GasTracker=your_api_key_here
```
5. Run the script (press `Ctrl + C` at any time to stop):
```bash
python tracker.py
```

## Example Output

```text
Fetching latest blockchain data...
Safe Gas Price: 0.42 Gwei
Proposed Gas Price: 0.45 Gwei
Fast Gas Price: 0.58 Gwei
Low gas fee detected! Ready to transact.
----------------------------------------
```
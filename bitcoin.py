import sys

import requests

API_KEY = "YOUR_API"
# Main function that checks for command-line arguments, retrieves the current Bitcoin price, and calculates the total amount in USD based on the provided BTC amount.
def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")
    try:
        btc_amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    price = get_bitcoin_price()
    total_amount = btc_amount * price
    print(f"${total_amount:,.4f}")

# Retrieves the current Bitcoin price in USD from the CoinCap API. If the request fails or the response is invalid, the program exits with an error message.
def get_bitcoin_price():
    try:

        url = "https://rest.coincap.io/v3/price/bysymbol/BTC"
        headers = {
            "Authorization": "Bearer " + API_KEY
        }

        response = requests.get(url, headers=headers)
        data = response.json()
        price = float(data["data"][0])

        return price
    except (requests.RequestException, KeyError, ValueError):
        sys.exit("Error: Failed to retrieve Bitcoin price.")


if __name__ == "__main__":
    main()
